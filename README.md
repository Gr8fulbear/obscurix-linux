# ObscurIX Linux (OiX)

**Operational uncertainty. Assured.**

**O for Obscurix, IX for Linux, nine for reasons unknown.**

Our assessment identified convenience as an insufficiently investigated source of security incidents. ObscurIX is conducting its removal assessment.

**[RFA-IX: Request for Authorized Confusion](RFA-IX.md)** invites contributors to explore command semantics, filesystem conventions and a future operational Linux environment. Start with the working Compliance Console below or a [bounded contributor task](docs/CONTRIBUTOR_TASKS.md). LOST, our penguin mascot, remains unavailable for location verification.


**SATIRE:** Obscurix is a fictional enterprise cybersecurity vendor. Obfuscation is not encryption or real security. Certifications, hardware and editions are fictional concepts.

## Actual project status

Development build, version `0.1.0-dev`; no released distribution, installer, ISO, desktop, hardware, hosted service or downloads. M0 documentation and site scaffold are drafted; M1 implements a read-only Python Compliance Console. Debian validation is pending. See [validation](docs/validation/REPORT.md), [roadmap](ROADMAP.md) and the [local issue tracker](docs/ISSUES.md).

Code and project documentation are available under the [MIT License](LICENSE). Artwork provenance is recorded in [the asset inventory](docs/DEPENDENCIES.md). Public GitHub publication is authorized for `gratefuldeadbolt/obscurix-linux`; publication status is tracked in [the launch record](docs/LAUNCH.md). No public ISO or hosted service is claimed.

## Run locally

Requires Python **3.12 or newer**, standard library only. No installation, elevation, packages or shell configuration changes required. From the repository root in PowerShell:

```powershell
python console.py
```

In a future disposable Debian test environment, use `python3 console.py` from the same checkout. That command has not yet been validated on Debian.

Inside the console:

```text
ls
peek -la
relocate "/h0M3$/Project Notes"
whereami
seek / -name "*.txt"
declassify peek
escape
```

`ls`, `cd`, `pwd` and other familiar commands display the joke, equivalent, usage and genuine upstream documentation reference. They do not perform the equivalent operation. Type the explicit Obscurix command to operate. `exit` displays escape guidance; `escape`, Ctrl+C or EOF exits immediately. Your original terminal remains available throughout; compatibility mode means leaving this process, not launching a nested shell.

Every launch creates and cleans up a new synthetic temporary tree. `/` means its virtual root, never the host filesystem. `relocate` changes console state only. `peek -l` displays file/directory type, not Unix permissions. `seek -name` uses case-sensitive glob matching on virtual basenames; quote patterns. No pipelines, redirection, variable expansion, host utilities, writes, privilege escalation, network access or package operations are supported. Errors return status 2 internally and keep the prompt usable. Startup errors exit 2; normal exit/EOF/Ctrl+C exit 0. No batch exit-status contract is offered.

## Custom labels and accessibility

```powershell
python console.py --map 'home=Personnel Space' --map '資料=文書'
python console.py --no-humor
```

Default labels are `home=h0M3$` and `etc=3tC!`. Mapping overrides take effect only for this session; directory contents never move. Sources are existing controlled directory basenames; labels apply consistently to matching components, not substrings. All displayed basenames must remain unique under Unicode NFC normalization and case folding, including unmapped names. Duplicate source options, ambiguous targets, separators, drive notation, dot segments and control characters are rejected. Literal symbols in labels are not shell-expanded. See [sandbox rules](docs/sandbox.md).

## Command matrix

Search with your editor/browser Find or `declassify SEARCH` inside the console. Generated from [the registry](src/obscurix/registry.py); expanded guidance is in [COMMANDS.md](COMMANDS.md) and [the website matrix](website/commands.html).

<!-- COMMANDS:START -->
| Familiar command | Obscurix | Status | Usage | Real help |
|---|---|---|---|---|
| ls | peek | implemented | `peek [-a] [-l] [PATH]` | [reference](https://www.gnu.org/software/coreutils/manual/html_node/ls-invocation.html) |
| cd | relocate | implemented | `relocate [PATH]` | [reference](https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html) |
| pwd | whereami | implemented | `whereami` | [reference](https://www.gnu.org/software/coreutils/manual/html_node/pwd-invocation.html) |
| whoami | identify | planned | `identify (proposed)` | [reference](https://www.gnu.org/software/coreutils/manual/html_node/whoami-invocation.html) |
| cp | possiblycopy | planned | `possiblycopy SOURCE DEST (planned)` | [reference](https://www.gnu.org/software/coreutils/manual/html_node/cp-invocation.html) |
| mv | misplace | planned | `misplace SOURCE DEST (planned)` | [reference](https://www.gnu.org/software/coreutils/manual/html_node/mv-invocation.html) |
| find | seek | implemented | `seek [PATH] [-name PATTERN]` | [reference](https://www.gnu.org/software/findutils/manual/html_mono/find.html) |
| grep | guess | planned | `guess PATTERN (planned)` | [reference](https://www.gnu.org/software/grep/manual/grep.html) |
| sudo, sudont | prettyplease | simulated | `prettyplease [REQUEST]` | [reference](https://www.sudo.ws/docs/man/sudo.man/) |
| wget | wregret | planned | `wregret URL (planned)` | [reference](https://www.gnu.org/software/wget/manual/wget.html) |
| apt update | apt contemplate | simulated | `apt contemplate` | [reference](https://manpages.debian.org/stable/apt/apt.8.en.html) |
| touch | requestconsent | planned | `requestconsent PATH (proposed)` | [reference](https://www.gnu.org/software/coreutils/manual/html_node/touch-invocation.html) |
| kill | terminate-request | planned | `terminate-request PID (proposed)` | [reference](https://www.gnu.org/software/bash/manual/html_node/Job-Control-Builtins.html) |
| chmod | chmodnt | planned | `chmodnt MODE PATH (planned)` | [reference](https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html) |
| fsck | integrity-review | planned | `integrity-review (proposed)` | [reference](https://manpages.debian.org/stable/util-linux/fsck.8.en.html) |
| man, help | declassify | implemented | `declassify [COMMAND|SEARCH TEXT]` | [reference](https://manpages.debian.org/stable/man-db/man.1.en.html) |
| exit | escape | implemented | `escape` | [reference](https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html) |
| ping localhost | verifyself | planned | `verifyself (proposed)` | [reference](https://manpages.debian.org/stable/iputils-ping/ping.8.en.html) |
<!-- COMMANDS:END -->

## Develop and verify

```powershell
python -m unittest discover -s tests -v
python scripts/generate_commands.py
python scripts/generate_commands.py --check
python scripts/check_site.py
```

Open `website/index.html` locally to view the static scaffold. It uses no remote fonts, trackers, forms or JavaScript. See [CONTRIBUTING.md](CONTRIBUTING.md), [ARCHITECTURE.md](ARCHITECTURE.md), and [SECURITY.md](SECURITY.md). The [master handover](MASTER_HANDOVER.md) is the original supplied brief (including its initial title typo); its historical status line is not a current progress claim.
