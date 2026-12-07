# Security and license audit

Date: 2026-12-07. Scope: the new tree that becomes `fixitneo/orca-governance-lab`. Private repositories were not opened for redistribution and were not scanned as if they were being published.

## License

| Material | Decision |
| --- | --- |
| Python, schemas, tests, examples, and docs written for this repository | MIT. Copyright 2026 Junhee Choi. New git history |
| `streetwriters/notesnook` and the public fork | GPL-3.0. Not copied into this tree |
| `fixitneo/ReadEat` | AGPL-3.0. Not copied into this tree |
| `personal_env_for_Yang` | No LICENSE file in the root listing. Not copied. Not given a license by this audit |
| Private broker, gateway, session archive, product trees | No publication license was established. Excluded |
| Third-party media under the personal storage tree | Not inspected for redistribution. Excluded |

MIT was chosen because the reference code is original and is meant to be reusable without the copyleft of the application forks. Those forks keep their own licenses in their own repositories.

## Secrets and sensitive data

Checked in this tree before the first commit:

- A pattern scan for GitHub tokens, AWS-style key ids, private-key blocks, local user paths, a known tunnel hostname, a known private address from older notes, and assignment-style API keys. Hits: 0.
- `gitleaks` is not installed on this machine. TruffleHog was not run. The pattern scan is the scan that was performed, not a claim that a second scanner passed.
- Documents mention tokens and secrets only as things not to send. No credential value is included.
- No session transcript, database, lease file, or signing key is in the tree.
- Case studies summarize private notes. They do not include local paths, process ids, or raw bench transcripts.

## Git history

This directory is a new repository. It does not import the history of any private project. That is deliberate: a history-wide secret review of those projects was not done, so their history stays unpublished.

## Operational systems

No private repository visibility was changed. No broker mode, enforce flag, or production lease file was edited. No application was submitted to the Claude for Open Source program.

## Residual risk

The pattern scan is not a proof that every future commit is clean. Contributors are asked in [SECURITY.md](SECURITY.md) not to add credentials. The private systems this text describes could still contain secrets; they are simply not in this tree.
