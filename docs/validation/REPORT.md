# Validation report — 2026-12-05

## Environment and scope

Local checkout: `C:\Users\user\obscurix-linux`. Windows 10 build 19045, 64-bit Python 3.14.7, Windows PowerShell 5.1, Git 2.54.0.windows.1. Exact runtime output is retained in portable-results.txt and shell-results.txt.

The starting directory was `C:\Users\user`, not a Git repository. Its directory listing and file creation were denied by the sandbox, so elevated tool execution was required for workspace access. Filename searches found no accessible Obscurix checkout or source handover in searched local folders; some existing unrelated directories were inaccessible, and cloud-sync folders were excluded from the final search. The proposed checkout path did not exist. No pre-existing user files were changed. MASTER_HANDOVER.md preserves the supplied chat brief, including the initial title typo. Its initial historical status is intentionally retained.

WSL discovery returned only `kali-linux` and `Ubuntu-24.04`, both stopped, WSL2. Neither was started or modified. VirtualBox's registered-VM list was empty. No existing Debian WSL distribution or disposable Debian VM was available in those inventories. No distribution or VM was installed. See environment.txt.

## Portable verification

Run from the repository root in PowerShell:

```powershell
.\scripts\verify.ps1
```

The final run executes 14 unit tests: **12 pass, 2 skip**. The Windows symlink test skips because link creation fails with WinError 1314 (privilege unavailable); the POSIX permission test skips because this is Windows. The real Windows junction escape test passes. Test coverage includes fixture-wide mapping round trips, custom labels, collisions (including Unicode normalization/case), quoting/Unicode, traversal, junction rejection, safe dispatch, planned/simulated commands, invalid usage, permission-error propagation, help consistency, EOF/Ctrl+C, parent process state, entry-point startup errors, and temporary-fixture cleanup.

Generated references pass `--check`. Static HTML checks pass for both pages: local links/fragments, one main heading, visible satire notices and no script/form/iframe content. No browser visual QA was performed. External documentation links are genuine upstream manual references but were not fetched or network-tested in this local pass.

The documented entry point `python console.py` was exercised as a subprocess with the recorded sample below and in an independent cleanup/exit-code test. PowerShell cwd, `ls` alias and Python command resolution remained unchanged after validation. The Python tests also compare process cwd/environment before and after console navigation. The implementation imports no subprocess facility at runtime and never invokes a normal-shell command.

## Short sample terminal session

```text
PS> python console.py
Obscurix Compliance Console 0.1.0-dev | SATIRE | temporary read-only demo
obscurix> ls
SATIRE: Directory enumeration is a known attacker technique. Incident reported.
Equivalent: peek [implemented]
Usage: peek [-a] [-l] [PATH]
Real help: https://www.gnu.org/software/coreutils/manual/html_node/ls-invocation.html
obscurix> relocate "/h0M3$/Project Notes"
/h0M3$/Project Notes
obscurix> whereami
/h0M3$/Project Notes
obscurix> seek / -name "*.txt"
/h0M3$/Project Notes/plan.txt
/h0M3$/welcome.txt
/h0M3$/資料/café.txt
obscurix> escape
Compatibility restored. Returned to your existing terminal.
PS>
```

This readable excerpt combines the recorded piped input with its output; it is not a screenshot or a claim of manual TTY testing. Full input/output is in portable-results.txt, including declassify, simulated/planned behavior and rejected traversal.

## Exactly what remains for Debian

1. Obtain an owner-approved existing/disposable Debian environment; record `/etc/os-release`, architecture, Python version and ordinary user identity. Select/verify a supported release when this environment is actually provisioned; no Debian release/tooling assumption is made here.
2. As an unprivileged user with Python 3.12+, run `python3 -m unittest discover -s tests -v`. Require `test_symlink_escapes_and_internal_links` and `test_real_posix_permission_error` to **pass**, not skip. Windows junction test should skip there.
3. Run `python3 scripts/generate_commands.py --check`, `python3 scripts/check_site.py`, and `python3 scripts/validate.py`; record logs on Debian. Verify quoted/Unicode paths and cleanup on its filesystem.
4. Exercise `python3 console.py` in an interactive Debian terminal: all six commands, custom `--map`, `--no-humor`, `escape`, Ctrl+C and Ctrl+D. Check startup rejection exits 2. Record a terminal transcript and verify the original shell's cwd, environment, command resolution, `pwd` and `ls` work before/after.
5. Verify no system files, shell configuration, credentials, privileges, utilities or package state changed. The prototype requires no package installation or elevation. Use only synthetic fixtures; do not run as root for the permission test.

These checks are not completed by Windows testing or by the existence of Kali/Ubuntu. There is no Debian compatibility, boot-image, installer, update-path or recovery claim. Live-build and XFCE checks belong to M4 and are not M1 acceptance checks.

## Known limitations / decisions

No hostile concurrent mutation protection; path validation is not a security boundary. Only synthetic, read-only fixtures are supported. `peek -l` reports type rather than full Unix metadata. No batch-shell compatibility contract, host command execution or data modification. A forcibly killed process may leave synthetic temporary data. No license grant, remote repository, hosted tracker, security contact, publication or domain/outreach decision has been finalized. M0 owner gates and M1 Debian acceptance remain open in docs/ISSUES.md.

## Public-launch preparation validation

The current working tree passed `python scripts/validate.py` on Windows with Python 3.14.7: 12 tests passed and 2 platform-dependent tests skipped. Generated command references and all three static pages passed their checks. The command-sequence subprocess completed successfully. The runner now emits UTF-8 output on Windows so Unicode fixture names do not fail under the legacy stdout encoding.

Linux/Windows CI is configured in `.github/workflows/checks.yml`, but hosted results are not yet available. Debian-specific validation remains pending. The older sample session and environment descriptions above are historical records, not the current banner or publishing state.
