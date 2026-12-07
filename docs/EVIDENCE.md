# Evidence

The index of claims and statuses is [EVIDENCE_LEDGER.json](../EVIDENCE_LEDGER.json).

`VERIFIED` in that file means a command in this publication session produced the result. The command is the unit-test run of the reference package. It is not a re-run of the private broker suite.

`REPORTED` means a private note or a public GitHub API response was read and copied into the claim in summarized form. The underlying private files are not attached.

`NOT_RUN` is reserved for jobs the source note already marked as not run, and for checks this publication refused to pretend had happened.

`INSUFFICIENT_EVIDENCE` means the topic was in scope and the supporting record was not available to be checked. Those topics stay open. They are not filled with plausible detail.

Do not add a badge, a star count, or a download number that the ledger cannot point at.
