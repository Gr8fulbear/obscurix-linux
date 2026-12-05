# Threat model — real constraints and fictional claims

## Real assets and threats

Assets: host filesystem, parent terminal state, credentials and user time. Inputs: console lines and mapping options. Trust: fixed source-controlled fixture generator and the local single-user process. Treat input as untrusted; never pass it to a shell or external process.

| Threat | Implemented mitigation | Remaining limit |
|---|---|---|
| Traversal / host paths | Fixture-relative virtual root, strict component checks, containment validation | Not a kernel sandbox |
| Symlink / junction escapes | Reject links during inventory and each traversed/read component | Check/use races under hostile concurrent changes |
| Ambiguous mappings | NFC + casefold output uniqueness, duplicate source rejection | Conservative global basename policy |
| Shell injection | shlex tokenization plus explicit dispatch; no runtime subprocess calls | No shell syntax compatibility |
| Accidental privileges / credentials | Simulation only; no credential prompts or host operations | The caller's Python process retains ordinary caller permissions |
| Lockout / delay | Immediate escape, EOF, Ctrl+C; no MFA or forced delays | Forced termination can leave synthetic temp data |

Tests are evidence of intended behavior, not a proof of isolation. Do not point this design at sensitive data or add a user-supplied backing tree. Verify Debian symlinks and real POSIX permissions before claiming Linux validation.

## Fictional threat model — satire

Adversaries possess advanced computational capabilities but limited spelling proficiency. Our proposed response is unusual directory spelling. This does not offer secrecy, encryption, authentication or protection from a capable attacker.
