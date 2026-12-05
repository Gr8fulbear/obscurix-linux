"""Read-only fixture view. This is not a security boundary against concurrent tampering."""
import os
import unicodedata
from pathlib import Path

class ConsoleError(ValueError):
    pass

def label_key(value):
    return unicodedata.normalize("NFC", value).casefold()

def valid_label(value):
    if (not value or value in (".", "..") or any(c in value for c in '/\\:')
            or any(unicodedata.category(c).startswith("C") for c in value)
            or value != value.strip() or value.endswith(".")):
        raise ConsoleError("Invalid path label")

class DemoTree:
    def __init__(self, root, mappings=None):
        self.root = Path(root).resolve(strict=True)
        self.cwd = ()
        self.mapping = dict(mappings or {})
        names = set()
        directories = set()
        for parent, dirs, files in os.walk(self.root, followlinks=False):
            for name in dirs + files:
                path = Path(parent) / name
                if path.is_symlink() or path.is_junction():
                    raise ConsoleError("Links are forbidden in the controlled filesystem")
                names.add(name)
            directories.update(dirs)
        for source, target in self.mapping.items():
            valid_label(source)
            valid_label(target)
            if source not in directories:
                raise ConsoleError(f"Mapping source is not a controlled directory: {source}")
        rendered = [label_key(self.mapping.get(name, name)) for name in names]
        if len(rendered) != len(set(rendered)):
            raise ConsoleError("Ambiguous mapping: labels collide (including case/Unicode)")
        self.reverse = {target: source for source, target in self.mapping.items()}

    def virtual(self, parts):
        return "/" + "/".join(self.mapping.get(part, part) for part in parts)

    def resolve(self, text="."):
        if not isinstance(text, str) or not text or '\\' in text or ':' in text:
            raise ConsoleError("Use virtual POSIX paths, not host paths")
        if any(unicodedata.category(c).startswith("C") for c in text):
            raise ConsoleError("Control characters are forbidden")
        parts = [] if text.startswith("/") else list(self.cwd)
        for token in text.split("/"):
            if token in ("", "."):
                continue
            if token == "..":
                if not parts:
                    raise ConsoleError("Path would leave the controlled filesystem")
                parts.pop()
            else:
                valid_label(token)
                source = self.reverse.get(token, token)
                if source in self.mapping and token != self.mapping[source]:
                    raise ConsoleError("Use the mapped virtual label")
                parts.append(source)
            # Validate every traversed component, even before a following '..'.
            self.checked(parts)
        path = self.checked(parts)
        return tuple(parts), path

    def checked(self, parts):
        current = self.root
        for part in parts:
            current = current / part
            if current.is_symlink() or current.is_junction():
                raise ConsoleError("Symlinks and junctions are forbidden")
            if not current.exists():
                raise ConsoleError("No such controlled path")
        try:
            current.resolve(strict=True).relative_to(self.root)
        except ValueError as error:
            raise ConsoleError("Path would leave the controlled filesystem") from error
        return current

    def relocate(self, text="/"):
        parts, path = self.resolve(text)
        if not path.is_dir():
            raise ConsoleError("Not a controlled directory")
        self.cwd = parts
        return self.virtual(parts)

    def peek(self, text=".", all_files=False, long=False):
        parts, path = self.resolve(text)
        children = sorted(path.iterdir(), key=lambda p: p.name) if path.is_dir() else [path]
        lines = []
        for child in children:
            relative = child.relative_to(self.root).parts
            self.checked(relative)
            if not all_files and child.name.startswith("."):
                continue
            label = self.mapping.get(child.name, child.name)
            suffix = "/" if child.is_dir() else ""
            prefix = ("directory " if child.is_dir() else "file      ") if long else ""
            lines.append(prefix + label + suffix)
        return "\n".join(lines)

    def seek(self, text=".", pattern="*"):
        import fnmatch
        parts, path = self.resolve(text)
        results = []
        def visit(current):
            relative = current.relative_to(self.root).parts
            self.checked(relative)
            if fnmatch.fnmatchcase(self.mapping.get(current.name, current.name), pattern):
                results.append(self.virtual(relative))
            if current.is_dir():
                for child in sorted(current.iterdir(), key=lambda p: p.name):
                    visit(child)
        visit(path)
        return "\n".join(results)

def populate(root):
    for name in ("home", "etc", "home/Project Notes", "home/資料"):
        (root / name).mkdir(parents=True, exist_ok=True)
    for name, content in {
        "home/welcome.txt": "Personnel onboarding record. Classification: unrestricted.\n",
        "home/Project Notes/plan.txt": "Reduce unauthorized usability.\n",
        "home/資料/café.txt": "Unicode is not encryption.\n",
        "etc/policy.conf": "productivity = suspicious\n",
        ".audit": "Fictional compliance complete.\n",
    }.items():
        (root / name).write_text(content, encoding="utf-8")
