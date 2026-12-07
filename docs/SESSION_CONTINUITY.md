# Session continuity

A later person or agent should be able to resume from a revision, a state, and the open blockers, without inheriting a private chat log.

The public handoff object is [schemas/session-handoff.schema.json](../schemas/session-handoff.schema.json). Required fields are the handoff id, subject id, revision, source actor, destination actor, state, blockers, and evidence references. Evidence references are receipt hashes or evidence names. They are not filesystem paths.

## What continuity is not

- The private session archive is not published and is not imported here.
- A long model transcript is not a handoff. The private bench notes showed transcripts that described edits while the tree did not contain them. The handoff schema has no field for that transcript on purpose.
- Two checkouts of the same private project are not automatically the same revision. The private audit called out three package identities. Continuity starts by writing down which identity is authoritative, not by assuming the newest directory is.

## How a resume should fail

If the destination cannot recompute the revision, the resume stops with `revision_mismatch`. If the blockers are unknown because the previous record was a private log that cannot be copied, the honest public state is `INSUFFICIENT_EVIDENCE`, not a reconstructed conversation.
