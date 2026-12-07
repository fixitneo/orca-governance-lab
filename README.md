# orca-governance-lab

Human-governed AI engineering infrastructure for multi-agent coordination, resource management, reproducible verification, session continuity, and evidence-gated execution.

[![ci](https://github.com/fixitneo/orca-governance-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/fixitneo/orca-governance-lab/actions/workflows/ci.yml)

This repository is an independent reference implementation and public map of a personal engineering system built by [Junhee Choi](https://for-jun.com). It is the public entrance to that work. It is not the [GNOME Orca](https://help.gnome.org/users/orca/stable/) screen reader, and it is not an official project of Anthropic, OpenAI, Google, Microsoft, or any other model vendor. The private broker, session archive, and operational configuration are not in this tree.

## Thesis

Engineering for human agency: AI should expand what a person can do without taking the decision away from them.

In this repository that sentence is a state machine. A worker can claim that it edited the subject. The claim moves the subject to `evidence_pending`. Release happens only after an independent check recomputes the same revision pin and the named human principal approves that pin. A self-report of success is not a release. A refused resource lease is `not_run`, not a passing test and not a model failure.

## What you can run

The package is the Python standard library only. From a checkout:

```bash
python -m unittest discover -s tests -v
python examples/evidence_gate_demo.py
```

On Windows PowerShell the same commands work. Python 3.11 or newer is required. There is no install step and no network call.

The example prints four outcomes:

- a worker claim of success is refused as `false_completion`
- a human rejection stays rejected
- a refused lease stays `not_run` with class `policy_refusal`
- a pin, a verifier pass, and a matching human approval produce `released`

The revision pin for the demo subject is checked against [benchmarks/vectors.json](benchmarks/vectors.json). That file is a hash vector, not a leaderboard.

## What the code is

| Piece | Role |
| --- | --- |
| `src/orca_governance/canonical.py` | Canonical JSON and SHA-256 revision pins |
| `src/orca_governance/receipt.py` | Frozen receipts whose hash covers the body |
| `src/orca_governance/machine.py` | Execution states and the human release gate |
| `src/orca_governance/harness.py` | Recomputes the chain and rejects a release the chain does not support |
| `src/orca_governance/failures.py` | Separates policy refusal, infrastructure, and model faults |
| `schemas/` | Receipt, subject, and handoff contracts |
| `tests/test_reference_model.py` | Refusal, tamper, rollback, and release tests |

`python -m orca_governance` runs the same demo when `PYTHONPATH` includes `src`.

## What the code is not

This library does not reserve CPUs, RAM, or a GPU. It does not launch Claude, Codex, Cursor, or a local model. It does not read a private database. The lease input is a boolean the caller supplies so the contract can be tested without a live broker.

The private system that motivated the contract was, on 2026-12-06, still in shadow mode. An independent audit job had been refused by its broker and was recorded as not run. Those facts are written up as reported evidence in [TECHNICAL_CASE_STUDIES.md](TECHNICAL_CASE_STUDIES.md). They were not re-executed to produce this repository, and this repository does not claim to be that broker.

## Map

The system-of-systems diagrams, with observed, partial, reference, and design-only edges labeled separately, are in [ORCA_SYSTEM_MAP.md](ORCA_SYSTEM_MAP.md).

The project-by-project record of what is public, what stays private, and what is only reported is [COMPLETE_PROJECT_INVENTORY.md](COMPLETE_PROJECT_INVENTORY.md).

## Status of the public program check

On 2026-12-07 the GitHub account `fixitneo` was 70 days old. The [Claude for Open Source Terms](https://www.anthropic.com/claude-for-oss-terms) require an account at least two years old, in addition to a maintainer or ecosystem-impact track. This account does not meet that general requirement, and the numeric maintainer thresholds are not met either. No application was submitted. The audit is [OSS_ELIGIBILITY_AUDIT.md](OSS_ELIGIBILITY_AUDIT.md). Publishing this repository is not treated as ecosystem impact.

## More documents

- [ARCHITECTURE.md](ARCHITECTURE.md)
- [SIX_MONTH_OSS_ROADMAP.md](SIX_MONTH_OSS_ROADMAP.md)
- [research/RESEARCH_PROPOSAL.md](research/RESEARCH_PROPOSAL.md) — planned study; no empirical results yet
- [research/AI_RESOURCE_ACQUISITION.md](research/AI_RESOURCE_ACQUISITION.md) — grant survey; applications in that file are unsent
- [CONTRIBUTING.md](CONTRIBUTING.md)
- [SECURITY.md](SECURITY.md)
- [docs/LIMITATIONS.md](docs/LIMITATIONS.md)
- [docs/ko/OVERVIEW.md](docs/ko/OVERVIEW.md)

## License

MIT. See [LICENSE](LICENSE). Code in this repository was written for publication. It is not a relicense of the GPL notesnook fork, the AGPL ReadEat tree, or any private project.
