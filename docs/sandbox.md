# Demo tree and mapping contract

Run `python console.py` from the repository root. This creates only synthetic fixtures in a fresh OS temporary directory. A normal exit removes that directory. Commands after fixture creation are read-only. No host-root option exists.

Virtual layout: `/h0M3$/welcome.txt`, `/h0M3$/Project Notes/plan.txt`, `/h0M3$/資料/café.txt`, `/3tC!/policy.conf`, and hidden `/.audit`. The actual backing directory uses `home` and `etc`; they are not the host's directories. Virtual `/` is not a filesystem mount.

`--map SOURCE=LABEL` customizes existing directory basenames. Repeated source overrides are errors. Distinct source basenames must produce distinct labels under NFC/casefold, including unmapped file names. A source that has a mapped label is reached only by that label. Mapping is component based; symbols have no wildcard meaning in navigation. `seek -name` separately supports glob patterns over rendered names.

Relative paths use virtual cwd; absolute paths use the demo root. `..` is allowed inside the tree, rejected above root. Forward slash is the only separator. Backslash, drive notation, invalid labels, links and junctions are rejected. Every component is checked even if followed by `..`. There is no fallback to host paths or the normal shell.

The normal terminal stays untouched: leave with `escape`, EOF or Ctrl+C. Traditional `exit` teaches the equivalent without exiting. No forced joke, delay, credentials or consent is required. `--no-humor` hides command jokes; the satire/status banner remains factual.

This is a demonstration, not a secure sandbox against other processes. Never substitute real data. On unhandled termination, any remaining directory contains synthetic text only.
