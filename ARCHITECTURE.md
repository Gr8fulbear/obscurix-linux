# Architecture

## ADR-001: user-space console, not a login shell

Accepted for M1. Python 3.12+ and its standard library parse input with `shlex.split(posix=True)`, match registry keys explicitly, teach familiar aliases, then dispatch six custom commands through an allowlist of handler functions. No runtime subprocesses, eval, shell interpolation or global string replacement. Quoting follows POSIX-style tokenization even on Windows. No pipeline or expansion syntax is interpreted.

The registry owns command names, aliases, jokes, usage, real help references and implementation states. The generator produces COMMANDS.md, the README matrix and website/commands.html. `--check` detects drift. Help URLs point to actual upstream manuals; these references are not claims of complete command compatibility.

## ADR-002: temporary, read-only data model

Accepted for M1. Each CLI invocation allocates `TemporaryDirectory`, writes a fixed synthetic fixture once, and then permits read-only listing/search and virtual navigation. `escape`, EOF and interruption leave the existing parent terminal. The context manager cleans up fixture data on normal exit and handled errors; a forcibly killed process may leave a harmless temporary directory.

Console state contains a backing-relative cwd tuple. No `os.chdir`, environment modification, credential collection, permission changes, package manager operations or system file writes. The fixture is the only data read by operation handlers. Python import caches and ordinary OS/antivirus activity are not sandbox writes by the command handlers.

## ADR-003: reversible component mapping

Accepted for M1. Map existing directory basenames to display labels, globally within the fixture. Preserve unmapped names. Require unique output labels under NFC normalization and case folding across all distinct fixture names. Reject unsafe labels and duplicate source options. Store the inverse map in memory; convert only whole validated components. Backing data never moves. Use the mapped spelling to access renamed directories.

Virtual absolute paths start at the fixture root. Relative paths start at console cwd. Reject attempts to walk above root, drive/backslash paths, control characters and every encountered symlink/junction, including components later removed by `..`. Re-resolve and check containment before reads. Fail closed on inaccessible paths and propagate errors to the prompt as status 2. Hidden files require `peek -a`; search includes them.

## Limits and future work

A Python path check is not an OS security boundary. There are check/use races if another process tampers with the temporary tree. The demo is single-user, synthetic and read-only, not suitable for hostile shared backing directories. No configurable host root is accepted. Future mutable operations require a fresh threat-model review and descriptor-relative Linux operations or stronger isolation as appropriate.

Debian stable and XFCE remain the eventual distro/desktop direction. No base version, live-build recipe, namespace, FUSE, encryption or real decoy root is implemented. The normal host root remains `/` on Linux. See docs/threat-model.md.
