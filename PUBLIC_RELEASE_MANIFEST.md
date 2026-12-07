# Public release manifest

Repository: `fixitneo/orca-governance-lab`
Intended visibility: public
License of new code: MIT
History: new. Private history is not included.

## Included

- Reference package `src/orca_governance` (canonical pins, receipts, state machine, harness, fault classes)
- Schemas for a receipt, a subject contract, and a session handoff
- Unit tests and `examples/evidence_gate_demo.py`
- Regression vector `benchmarks/vectors.json`
- Architecture, system map, inventory, case studies, eligibility audit, and roadmap
- GitHub Actions workflow `.github/workflows/ci.yml` using `actions/checkout@v7` and `actions/setup-python@v7`

## Excluded

- Private broker source, databases, lease files, and receipts in raw form
- Session archives and chat transcripts
- Environment files, tokens, cookies, and signing keys
- Unlicensed `personal_env` code
- GPL and AGPL application trees (they stay in their own repositories)
- Copyrighted media
- Internal hostnames and local account paths

## Claim boundary

Case-study numbers from private notes are summaries marked `REPORTED` or `NOT_RUN`. They are not artifacts of this release's CI run. The release's own test claim is the public suite only.

Published commit: `881ee119ae637cc93c30098a066488de38a3524b`.

Release: https://github.com/fixitneo/orca-governance-lab/releases/tag/v0.1.0

The receipt commit that records those URLs is later than the tag. See [PUBLICATION_RECEIPT.md](PUBLICATION_RECEIPT.md).
