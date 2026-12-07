# Human oversight

The principal is an argument to `ExecutionMachine`, not a login system. The check is still specific.

- Approval and rollback compare `principal_id` to the id stored when the machine was created.
- Approval carries the revision digest. A yes for a different digest is `revision_mismatch` and does not change state.
- A yes given before the verifier has passed is `contract_violation`. The person cannot replace the evidence check by outranking it.
- A no moves the subject to `rejected`. Later `release` is `false_completion`.
- Rollback is allowed after failure, rejection, or release, and only for that principal. Rollback clears the verified bit.

This models a release gate. It does not authenticate a person, store a password, or sign a legal document.

In the private notes, a bounded enforce change was waiting on both an independent audit pass and a person. The audit had not passed. This repository does not record that private gate as open.

The same rule applies to publishing. Private trees stay private until a person can show a clean license, a clean history, and no secrets. Failure to meet an open-source program's numeric bar is not fixed by filing the form anyway. The eligibility audit records that decision.
