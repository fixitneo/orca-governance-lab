# Verification protocol

A result is one of four statuses. Do not promote a status because a narrative would be cleaner.

| Status | Rule |
| --- | --- |
| `VERIFIED` | Re-executed while producing this repository, and the command output matches the claim |
| `REPORTED` | Written in an existing note or receipt. Not re-executed here |
| `NOT_RUN` | The note itself says the job did not run, or a broker receipt says `admitted: false` |
| `INSUFFICIENT_EVIDENCE` | The claim was not found in a record this session could read |

## Reference procedure

This is the procedure the public package enforces.

1. Pin the subject with `pin_revision` before admission.
2. If the lease input is false, emit `result=not_run` and `failure_class=policy_refusal`. Do not start.
3. Accept a worker claim only as a move to `evidence_pending` or `failed`.
4. Recompute the pin from the bytes under review. A different digest is `revision_mismatch`.
5. Require the evidence names the contract listed. Absence is `evidence_missing`.
6. Accept human approval only from the named principal, only for that digest, and only after step 4 and 5 passed.
7. Release only from `human_approved`. Any earlier `release` is `false_completion` and does not change state to `released`.
8. Recompute every receipt hash and every predecessor link before trusting a chain.

`python -m unittest discover -s tests -v` is the check for this procedure.

## Private procedure, as recorded

The private notes describe a stricter operational version: an immutable package id shared by the running config and the coordinator, a broker admission, then an independent audit, then a human decision before any enforce switch. On 2026-12-06 the audit job `G08-reaudit-r3` was `REFUSED_BY_BROKER` and the notes say not to mark not-run rows as passes. That operational procedure was **not** re-run for this repository. Its status in [EVIDENCE_LEDGER.json](../EVIDENCE_LEDGER.json) is `NOT_RUN` for the audit and `REPORTED` for the refusal receipt.

## What verification is not

A green unit-test file in a dirty working tree is not an immutable pin. A gateway status of ready is not a worker id. A model transcript that describes a file edit is not a diff. A new public repository is not evidence that an older private test suite passed.
