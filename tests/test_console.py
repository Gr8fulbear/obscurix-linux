import contextlib
import io
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from obscurix.console import Console, main, parse_mappings
from obscurix.registry import COMMANDS
from obscurix.tree import ConsoleError, DemoTree, populate

class ConsoleTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        # Windows runners may return an 8.3 TEMP alias; compare canonical paths.
        self.root = Path(self.temporary.name).resolve(strict=True)
        populate(self.root)
        self.tree = DemoTree(self.root, parse_mappings([]))
        self.console = Console(self.tree)

    def test_mapping_round_trip_for_every_fixture(self):
        for path in self.root.rglob("*"):
            parts = path.relative_to(self.root).parts
            decoded, resolved = self.tree.resolve(self.tree.virtual(parts))
            self.assertEqual(decoded, parts)
            self.assertEqual(resolved, path)

    def test_custom_mapping_and_collisions(self):
        tree = DemoTree(self.root, {"home": "Personnel Space", "資料": "文書"})
        self.assertEqual(tree.relocate('/Personnel Space/文書'), '/Personnel Space/文書')
        for mapping in ({"home": "etc"}, {"home": "X", "etc": "x"},
                        {"home": "../outside"}, {"home": "C:drive"},
                        {"missing": "label"}, {"home": "."},
                        {"home": "café.txt"}):
            with self.subTest(mapping=mapping), self.assertRaises(ConsoleError):
                DemoTree(self.root, mapping)
        with self.assertRaises(ConsoleError):
            parse_mappings(["home=x", "home=y"])

    def test_unicode_normalization_collision(self):
        with self.assertRaises(ConsoleError):
            DemoTree(self.root, {"home": "cafe\u0301.txt"})

    def test_quoted_unicode_and_navigation(self):
        output, status = self.console.execute('relocate "/h0M3$/Project Notes"')
        self.assertEqual((output, status), ('/h0M3$/Project Notes', 0))
        self.assertEqual(self.console.execute('relocate ..'), ('/h0M3$', 0))
        self.assertEqual(self.console.execute('relocate 資料'), ('/h0M3$/資料', 0))
        self.assertIn('café.txt', self.console.execute('peek -la')[0])
        self.assertEqual(self.console.execute('whereami')[0], '/h0M3$/資料')

    def test_traversal_and_host_paths(self):
        for text in ('..', '/../../etc', '/h0M3$/../../etc', 'C:/Windows',
                     'C:\\Windows', '/etc/passwd', '/home', '/h0M3$/missing/..'):
            with self.subTest(text=text), self.assertRaises(ConsoleError):
                self.tree.resolve(text)

    def test_symlink_escapes_and_internal_links(self):
        with tempfile.TemporaryDirectory() as outside:
            for target in (Path(outside), self.root / 'home'):
                link = self.root / 'link'
                try:
                    link.symlink_to(target, target_is_directory=True)
                except OSError as error:
                    self.skipTest(f"Symlink creation unavailable: {error}")
                try:
                    for operation in (lambda: self.tree.resolve('/link'),
                                      lambda: self.tree.resolve('/link/..'),
                                      lambda: self.tree.peek('/'),
                                      lambda: self.tree.seek('/'),
                                      lambda: DemoTree(self.root)):
                        with self.assertRaises(ConsoleError):
                            operation()
                finally:
                    link.unlink()

    @unittest.skipUnless(os.name == 'nt', 'Windows junction test')
    def test_windows_junction_escape(self):
        with tempfile.TemporaryDirectory() as outside:
            link = self.root / 'junction'
            result = subprocess.run(
                ['powershell.exe', '-NoProfile', '-Command',
                 'New-Item -ItemType Junction -Path $env:OBSCURIX_TEST_LINK -Target $env:OBSCURIX_TEST_TARGET | Out-Null'],
                env=dict(os.environ, OBSCURIX_TEST_LINK=str(link), OBSCURIX_TEST_TARGET=outside),
                capture_output=True, text=True)
            if result.returncode:
                self.fail(result.stderr)
            try:
                for operation in (lambda: self.tree.resolve('/junction'),
                                  lambda: self.tree.resolve('/junction/..'),
                                  lambda: self.tree.peek('/'),
                                  lambda: self.tree.seek('/'),
                                  lambda: DemoTree(self.root)):
                    with self.assertRaises(ConsoleError):
                        operation()
            finally:
                link.rmdir()

    @unittest.skipIf(os.name == 'nt', 'POSIX permission test requires Linux')
    def test_real_posix_permission_error(self):
        if os.geteuid() == 0:
            self.skipTest('Run as an unprivileged user to verify POSIX denial')
        directory = self.root / 'restricted'
        directory.mkdir()
        directory.chmod(0)
        try:
            output, status = self.console.execute('peek /restricted')
            self.assertEqual(status, 2)
            self.assertIn('Error:', output)
        finally:
            directory.chmod(0o700)

    def test_peek_seek_and_errors(self):
        self.assertNotIn('.audit', self.console.execute('peek')[0])
        self.assertIn('.audit', self.console.execute('peek -la')[0])
        result, code = self.console.execute('seek / -name "*.txt"')
        self.assertEqual(code, 0)
        self.assertIn('/h0M3$/Project Notes/plan.txt', result)
        for line in ('peek -z', 'peek a b', 'whereami extra', 'relocate /h0M3$/welcome.txt',
                     'seek / -exec rm', 'declassify nonexistent', 'escape extra', '"unterminated'):
            self.assertEqual(self.console.execute(line)[1], 2, line)
        with patch.object(self.tree, 'peek', side_effect=PermissionError('denied')):
            self.assertEqual(self.console.execute('peek'), ('Error: denied', 2))

    def test_registry_guidance_and_help_consistency(self):
        for command in COMMANDS:
            for alias in command.aliases:
                output, status = self.console.execute(alias)
                self.assertEqual(status, 0)
                for value in (command.joke, command.name, command.usage, command.reference, command.status):
                    self.assertIn(value, output)
            self.assertEqual(self.console.execute(command.name + ' --help')[1], 0)
        self.assertIn('peek', self.console.execute('declassify ls')[0])
        self.assertTrue(self.console.running)  # exit teaches, escape actually exits
        self.assertEqual(self.console.execute('escape')[1], 0)
        self.assertFalse(self.console.running)

    def test_planned_and_simulated_never_execute(self):
        before = {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        for line, status in [('possiblycopy a b', 2), ('prettyplease rm -rf /', 0),
                             ('apt contemplate', 0), ('rm -rf /', 2),
                             ('peek; whoami', 2), ('$(whoami)', 2)]:
            self.assertEqual(self.console.execute(line)[1], status)
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()})

    def test_parent_process_and_environment_unchanged(self):
        cwd, environment = Path.cwd(), dict(os.environ)
        self.console.execute('relocate /h0M3$')
        self.console.execute('sudo anything')
        self.assertEqual(Path.cwd(), cwd)
        self.assertEqual(dict(os.environ), environment)

    def test_no_humor_and_eof_interrupt(self):
        output, _ = Console(self.tree, humor=False).execute('ls')
        self.assertNotIn('SATIRE:', output)
        for error in (EOFError, KeyboardInterrupt):
            with patch('builtins.input', side_effect=error), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main([]), 0)

    def test_documented_entrypoint_cleanup_and_exit_codes(self):
        with tempfile.TemporaryDirectory() as temp:
            env = dict(os.environ, TMP=temp, TEMP=temp, TMPDIR=temp, PYTHONIOENCODING='utf-8')
            result = subprocess.run([sys.executable, 'console.py'], cwd=ROOT,
                                    input='peek\nrelocate "/h0M3$/資料"\nwhereami\nescape\n',
                                    capture_output=True, text=True, encoding='utf-8', env=env)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('/h0M3$/資料', result.stdout)
            self.assertEqual(list(Path(temp).glob("obscurix-demo-*")), [])
            invalid = subprocess.run([sys.executable, 'console.py', '--map', 'home=3tC!'],
                                     cwd=ROOT, capture_output=True, text=True, env=env)
            self.assertEqual(invalid.returncode, 2)
            self.assertEqual(list(Path(temp).glob("obscurix-demo-*")), [])

if __name__ == '__main__':
    unittest.main()



