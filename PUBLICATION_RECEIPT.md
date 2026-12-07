# Publication receipt

Recorded 2026-12-07 after the push. This file was added in a follow-up commit, so it is not inside tag `v0.1.0`. The tag points at the code commit below.

| Item | Value |
| --- | --- |
| Repository | https://github.com/fixitneo/orca-governance-lab |
| Visibility | public |
| Default branch | main |
| Code commit | `881ee119ae637cc93c30098a066488de38a3524b` |
| Release | https://github.com/fixitneo/orca-governance-lab/releases/tag/v0.1.0 |
| Release target | `881ee119ae637cc93c30098a066488de38a3524b` |
| CI run | https://github.com/fixitneo/orca-governance-lab/actions/runs/47786277089 |
| CI conclusion | success |
| CI jobs | `test (ubuntu-latest, 3.11)`, `test (ubuntu-latest, 3.13)`, `test (windows-latest, 3.11)`, `test (windows-latest, 3.13)`, each success |
| Local tests before push | `python -m unittest discover -s tests -v` — 14 tests, OK. Example exit 0 |
| License | MIT for this repository's new code |
| History | new. No private history was pushed |
| Profile entrance | https://github.com/fixitneo/fixitneo |
| Topics | ai-engineering, governance, multi-agent, python, verification |

## What was published

The reference package in `src/orca_governance`: revision pins, receipt chain, execution state machine, human approval bound to a revision, lease refusal as `not_run`, and the fault split between infrastructure and model failure. Schemas, tests, the example, and the public write-up of the private system were included. The private broker was not.

## What was not done

- No private repository was switched to public.
- No broker mode or enforce flag was changed.
- No Claude for Open Source application was submitted. Verdict: INELIGIBLE. See [OSS_ELIGIBILITY_AUDIT.md](OSS_ELIGIBILITY_AUDIT.md).
- `gitleaks` was not installed. The pre-commit check was a pattern scan with zero hits, documented in [SECURITY_AND_LICENSE_AUDIT.md](SECURITY_AND_LICENSE_AUDIT.md).

## Public readability

GitHub's contents API returned `README.md` on the public repository after the push. The release URL above resolved to tag `v0.1.0` at the code commit.
