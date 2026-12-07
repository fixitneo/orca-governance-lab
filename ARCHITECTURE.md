# Architecture

This repository has two layers of architecture, and they are not the same thing.

The **reference layer** is the Python package in `src/orca_governance`. It runs on a checkout with no services. Its job is to make one rule executable: a worker cannot release its own work.

The **system layer** is the private engineering environment that the reference layer is a public model of. Parts of that environment exist and have written receipts. Parts are shadow, untested, or only designed. [ORCA_SYSTEM_MAP.md](ORCA_SYSTEM_MAP.md) draws those differences. This file explains the reference layer and the rule used when talking about the private layer.

## Reference pipeline

```mermaid
flowchart TD
  proposed["proposed"] --> contracted["contracted<br/>revision pinned"]
  contracted --> lease{"lease granted?"}
  lease -->|no| refused["stay contracted<br/>result not_run<br/>policy_refusal"]
  lease -->|yes| running["running"]
  running --> claim{"worker claim"}
  claim -->|fail| failed["failed<br/>infrastructure or model"]
  claim -->|success| pending["evidence_pending"]
  pending --> verify{"verifier recomputes pin<br/>and required evidence"}
  verify -->|mismatch or missing| failed
  verify -->|pass| verified["independently_verified"]
  verified --> human{"principal approves<br/>this revision?"}
  human -->|no| rejected["rejected"]
  human -->|yes| approved["human_approved"]
  approved --> released["released"]
  pending -->|release called early| falseDone["false_completion<br/>state unchanged"]
```

Every arrow above is implemented in `ExecutionMachine` and covered by `tests/test_reference_model.py`. A receipt is appended for the accepted and the refused transitions that the machine records. The receipt body is canonicalized and hashed. The next receipt stores the previous hash.

## Contracts

- **Revision.** `pin_revision` hashes canonical UTF-8 JSON with sorted keys and no insignificant whitespace. The demo subject pin is frozen in `benchmarks/vectors.json`.
- **Receipt.** `schemas/verification-receipt.schema.json` lists the fields. `failure_class` is null on a pass. `result` is one of `pass`, `fail`, `refuse`, and `not_run`.
- **Handoff.** `schemas/session-handoff.schema.json` is a minimum public record: who held the subject, which revision, which state, which blockers, which evidence hashes. It is not a dump of a private chat.
- **Human decision.** `human_decide` checks the principal id and the revision. Approval before independent verification is a contract violation. Approval of a different revision is a revision mismatch.

## Fault order

`classify_execution_fault` keeps causes from being rewritten as the symptom that showed up last. A human stop wins over a lease refusal. A lease refusal wins over a broken harness. A broken harness wins over a model that did not edit files. The private bench note from 2026-12-06 is an example of why: an isolated-mode Python process could not import the work, and that was an infrastructure fault; after that was fixed, a small local model still did not edit files, and that was a model fault. This package encodes the distinction. It does not re-run that bench.

## How to talk about the private system

Use these words in the docs of this repository:

| Word | Meaning |
| --- | --- |
| Reference | Implemented and tested in this public package |
| Observed | A private receipt or note recorded it. This publication did not re-run it |
| Partial | Private code or process exists, and the same note says the link is incomplete |
| Design | Intended, without a receipt that it is running |
| Not run | The private note itself says the job did not run. It is not a pass |

Observed numbers stay in [TECHNICAL_CASE_STUDIES.md](TECHNICAL_CASE_STUDIES.md) with status `REPORTED` or `NOT_RUN`. The evidence index is [EVIDENCE_LEDGER.json](EVIDENCE_LEDGER.json).
