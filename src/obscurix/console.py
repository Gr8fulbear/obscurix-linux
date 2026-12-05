"""Explicit command dispatch; never executes a host command."""
import argparse
import shlex
import sys
import tempfile
from pathlib import Path
from .registry import COMMANDS, describe
from .tree import ConsoleError, DemoTree, populate

class Console:
    def __init__(self, tree, humor=True):
        self.tree = tree
        self.humor = humor
        self.running = True
        self.last_status = 0
        self.handlers = {
            "peek": self.peek, "relocate": self.relocate,
            "whereami": self.whereami, "seek": self.seek,
            "declassify": self.declassify, "escape": self.escape,
        }
        self.lookup = {c.name: c for c in COMMANDS}
        self.aliases = {alias: c for c in COMMANDS for alias in c.aliases}

    def execute(self, line):
        try:
            tokens = shlex.split(line, posix=True)
            if not tokens:
                return "", 0
            match = None
            for size in (2, 1):
                key = " ".join(tokens[:size])
                if key in self.lookup or key in self.aliases:
                    match = (key, size)
                    break
            if match is None:
                raise ConsoleError("Unsupported command. Use declassify; no host command was run.")
            key, size = match
            command = self.lookup.get(key) or self.aliases[key]
            args = tokens[size:]
            if key in self.aliases:
                # Familiar commands teach; only an explicit custom command operates.
                result = describe(command, self.humor)
            elif args == ["--help"]:
                result = describe(command, self.humor)
            elif command.status == "simulated":
                result = describe(command, self.humor) + "\nSIMULATED: no host action performed."
            elif command.status == "planned":
                self.last_status = 2
                return describe(command, self.humor) + "\nPLANNED: not implemented.", 2
            else:
                result = self.handlers[command.name](args)
            self.last_status = 0
            return result, 0
        except (ValueError, OSError) as error:
            self.last_status = 2
            return f"Error: {error}", 2

    def peek(self, args):
        all_files = long = False
        paths = []
        options = True
        for arg in args:
            if options and arg == "--":
                options = False
            elif options and arg.startswith("-"):
                if arg == "-" or any(c not in "al" for c in arg[1:]):
                    raise ConsoleError("Usage: peek [-a] [-l] [PATH]")
                all_files |= "a" in arg
                long |= "l" in arg
            else:
                paths.append(arg)
        if len(paths) > 1:
            raise ConsoleError("peek accepts at most one path")
        return self.tree.peek(paths[0] if paths else ".", all_files, long)

    def relocate(self, args):
        if len(args) > 1:
            raise ConsoleError("Usage: relocate [PATH]")
        return self.tree.relocate(args[0] if args else "/")

    def whereami(self, args):
        if args:
            raise ConsoleError("Usage: whereami")
        self.tree.checked(self.tree.cwd)
        return self.tree.virtual(self.tree.cwd)

    def seek(self, args):
        path, pattern = ".", "*"
        if args and args[0] != "-name":
            path, args = args[0], args[1:]
        if args:
            if len(args) != 2 or args[0] != "-name":
                raise ConsoleError("Usage: seek [PATH] [-name PATTERN]")
            pattern = args[1]
        return self.tree.seek(path, pattern)

    def declassify(self, args):
        query = " ".join(args).casefold()
        matches = [c for c in COMMANDS if not query or query in
                   " ".join((c.name, *c.aliases, c.joke, c.usage)).casefold()]
        if not matches:
            raise ConsoleError("No command matches the help query")
        return "\n\n".join(describe(c, self.humor) for c in matches)

    def escape(self, args):
        if args:
            raise ConsoleError("Usage: escape")
        self.running = False
        return "Compatibility restored. Returned to your existing terminal."

def parse_mappings(values):
    mappings = {"home": "h0M3$", "etc": "3tC!"}
    seen = set()
    for value in values:
        source, sep, target = value.partition("=")
        if not sep or source in seen:
            raise ConsoleError("Use --map SOURCE=LABEL once per source")
        seen.add(source)
        mappings[source] = target
    return mappings

def main(argv=None):
    parser = argparse.ArgumentParser(description="Obscurix Compliance Console - read-only controlled environment")
    parser.add_argument("--map", action="append", default=[], metavar="SOURCE=LABEL",
                        help="Override a controlled directory label, e.g. home=Personnel")
    parser.add_argument("--no-humor", action="store_true", help="Hide command jokes")
    options = parser.parse_args(argv)
    try:
        with tempfile.TemporaryDirectory(prefix="obscurix-demo-") as temporary:
            root = Path(temporary)
            populate(root)
            console = Console(DemoTree(root, parse_mappings(options.map)), not options.no_humor)
            print("Obscurix Compliance Console 0.1.0-dev | SATIRE | controlled read-only environment")
            print("Use declassify for help; escape, EOF, or Ctrl+C returns to your normal terminal.")
            while console.running:
                try:
                    line = input("obscurix> ")
                except (EOFError, KeyboardInterrupt):
                    print("\nCompatibility restored.")
                    return 0
                output, status = console.execute(line)
                if output:
                    print(output)
            return 0
    except (ConsoleError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())

