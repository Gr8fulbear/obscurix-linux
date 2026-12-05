"""Reproducible portable M1 validation; orchestrated by PowerShell."""
import os
from pathlib import Path
import platform
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]

def main():
    # Preserve Unicode fixture names when Windows stdout uses a legacy encoding.
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    print(f'Platform: {platform.platform()}')
    print(f'Python: {sys.version}')
    print('Working directory: ' + str(Path.cwd()))
    suite = unittest.defaultTestLoader.discover(str(ROOT / 'tests'))
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(suite)
    if not result.wasSuccessful():
        return 1
    for script, args in [('generate_commands.py', ['--check']), ('check_site.py', [])]:
        checked = subprocess.run([sys.executable, str(ROOT / 'scripts' / script), *args],
                                 cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
        print(checked.stdout, end='')
        if checked.returncode:
            print(checked.stderr)
            return checked.returncode
    session = '\n'.join(['ls', 'peek -la', 'relocate "/h0M3$/Project Notes"',
                         'whereami', 'seek / -name "*.txt"', 'declassify peek',
                         'prettyplease', 'possiblycopy a b', 'relocate /../../etc', 'escape', ''])
    print('\nSAMPLE INPUT\n' + session)
    checked = subprocess.run([sys.executable, 'console.py'], cwd=ROOT, input=session,
                             capture_output=True, text=True, encoding='utf-8',
                             env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    print('SAMPLE OUTPUT\n' + checked.stdout)
    if checked.returncode:
        print(checked.stderr)
        return checked.returncode
    print(f'Portable tests: {result.testsRun - len(result.skipped)} passed; {len(result.skipped)} skipped.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
