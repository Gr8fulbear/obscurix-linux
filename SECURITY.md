# Security — genuine software policy

The Compliance Console operates on synthetic fixtures. Its fictional security posture does not provide encryption or a security boundary. Do not store real secrets in its fixtures. See the architecture and threat model for containment limits and concurrent-tampering risks.

## Real vulnerability reports

Reproducible traversal, link escapes, unintended host command execution, credential access and unsafe cleanup are genuine bugs. Stop using the affected build, preserve a minimal synthetic reproduction, and report privately to the repository owner through an owner-approved channel. Private vulnerability reporting is enabled at https://github.com/Gr8fulbear/obscurix-linux/security/advisories/new. Use that form for real vulnerabilities. Do not post credentials or exploit details publicly. There is no published release with a support commitment yet and no promised bounty or response SLA.

## Fictional advisories

**SATIRE:** `OBS-2026-0001 — Authorized User Successfully Accesses File` is fictional. Fictional notices use OBS identifiers, never invented CVEs. Mock certifications and assurances do not establish security properties. Real defects, fixes and test results belong in genuine release notes and validation records.
