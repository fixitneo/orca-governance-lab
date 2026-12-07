# Technical case studies

Format: problem, constraints, root cause, design decision, implementation, verification, remaining limits, reusable lesson.

Status words follow [docs/VERIFICATION_PROTOCOL.md](docs/VERIFICATION_PROTOCOL.md). Nothing private was re-run to upgrade a status. The only `VERIFIED` block in this file is the public reference suite at the end.

## F1. Verification integrity

**Status:** `REPORTED` for the private notes. `NOT_RUN` for the independent audit. `VERIFIED` only for the public analogue in F9.

**Problem.** A development tree can pass many tests while the package an auditor would actually run is a different tree, and a refused audit can be narrated as progress.

**Constraints.** Do not weaken broker reserves. Do not switch enforcement on. Do not mark a not-run row as a pass. Do not invent missing lease history.

**Root cause, as the notes state it.** On 2026-12-06 three identities were in play: a dirty development tree, one live package id, and a different coordinator package root. The independent job `G08-reaudit-r3` returned `admitted: false`, reasons on CPU percent and RAM, result `REFUSED_BY_BROKER`, while the note's short Codex window showed 0 percent used. A read-only follow-up said hysteresis was publishing available capacity as 0 even when a fresh sample sat above the reserve. Separately, lease history kept a short tail and did not append a displaced hold, so dropped rows could not be reconstructed honestly.

**Design decision.** Keep the refusal. Do not lower the reserve to obtain a pass. Do not call the job done. Publish an immutable pin only from a clean revision, and do not use the audit name until a broker-admitted run exists. In the public model, encode the same refusal as `not_run` / `policy_refusal`, and refuse release without a recomputed pin.

**Implementation.** Private: receipts and a defect register, not modified by this publication. Public: `ExecutionMachine.request_lease`, `start`, and `independent_verify`.

**Verification.** The checkpoint read for this publication says 173 tests passed in the private development tests and 31 passed in a gateway slice, and that a scenario file had 200 rows which must not be treated as passes when they were not run. This session did not re-execute that suite. An older figure of 162 passing tests was not the number in that checkpoint and is not adopted. A smaller private slice was described as 15 passed on a dirty tree and explicitly not an audit pass. The audit itself is `NOT_RUN`.

**Remaining limits.** Shadow mode and enforcement-off were the recorded operating state. Package activation still wanted an explicit human step. Hysteresis can refuse a machine that a single fresh sample says is free; the notes treat that as a reason to wait, not to edit the threshold.

**Lesson.** A green test log and an admitted independent run are different events. Collapse them and the gate is decorative.

## F2. Gateway integration

**Status:** `REPORTED`. Live end-to-end is `NOT_RUN` / `NOT_TESTED` in the source note.

**Problem.** A planner needed to submit work to a loopback service without the service pretending that "ready" meant a worker had started.

**Constraints.** Tests must use a temporary database, not a production store. A person, not chat text, approves. Do not dispatch the coordinator as a side effect of a read-only check.

**Root cause.** Thread use of SQLite, lock timing, and a shadow bridge that can store a placeholder when no coordinator row exists. A defect note says one bounded-retry test failed in a suite and passed on the next run and when run alone, and the failing assertion line was not kept. Default submit stops at ready or waiting for a workspace.

**Design decision.** Call the HTTP integration verified only for the test that was actually run in that note, and keep ready distinct from a worker id. Leave native end-to-end as not tested.

**Implementation.** Private gateway code. Not copied here. The public handoff and receipt schemas are the reusable record, not the server.

**Verification.** The private handoff called the HTTP tests an integration verification for thread-local SQLite with WAL. This publication did not run them, so the status stays `REPORTED`. Native planner end-to-end and two named gateway checks were `NOT_TESTED` in that handoff.

**Remaining limits.** A flake whose assertion was not retained is still a flake. Shadow placeholders must not be counted as dispatch.

**Lesson.** Service readiness and execution evidence are different fields. A retry that passes later does not delete the earlier failure; it needs a retained assertion if anyone wants to claim it is gone.

## F3. Backup and recovery integrity

**Status:** `INSUFFICIENT_EVIDENCE` for hash manifests, contamination detection, and recovery rehearsal.

**Problem.** A private task product has a backup-and-restore workstream in the document index, with design notes and one verification note.

**What was checked.** The index entry and its section counts. The verification note itself was not opened in this session. No hash manifest was recomputed. No restore rehearsal was run.

**Decision.** Do not describe a contamination detector or a recovery proof that this session did not see.

**Lesson.** An index proves that a workstream existed. It does not prove the backup round-tripped.

## F4. Local coding-agent evaluation

**Status:** `REPORTED`.

**Problem.** A bench scored models at 0 and it was not obvious whether the harness or the model had failed.

**Constraints.** Keep isolated, reproducible checks. Do not enable automatic coding for a model whose security score missed the cutoff. Do not let an inference-only class write code.

**Root cause.** Hidden acceptance checks invoked isolated-mode Python on 3.14. That mode omitted the working directory from the import path, so modules failed to import even when edits were present. After the harness inserted the working directory on the path explicitly, an 8B local model still scored 0.0 on coding tasks: several tasks showed no tool events and no resulting files, while the transcript described work. The note calls that model and tool use, not the import bug.

**Design decision.** Fix the harness, then score again. Record file-change and tool-use counts. Leave the 8B model disabled for coding. Leave automatic coding off where the security score was below the recorded cutoff.

**Implementation.** Private bench runner. Public: `classify_execution_fault`, which returns infrastructure when the harness is broken even if a model-fault flag is also set.

**Verification.** The diagnosis table, not re-run here, lists coding scores of 0.8, 0.6, and 0.0 for three local models after the harness change, and per-task wall times with tool-event counts for the 0.0 model. A 2026-12-07 gate receipt then refused to start one local run because observations were stale and quota demand was incomplete. No model was loaded and no reservation was written. That refusal is `NOT_RUN`, not a new score.

**Remaining limits.** Scores are single-session reports. They are not a public leaderboard.

**Lesson.** Split "the checker could not see the files" from "the model did not change the files" before changing policy or models.

## F5. Project development control

**Status:** `REPORTED` from a 2026-11-23 self-test note. Not re-run here.

**Problem.** Multi-repository development needs a checker that fails closed when git state, timeouts, or secrets are involved, without printing the secret it was given as a fixture.

**Constraints.** Do not open protected files. Do not treat a synthetic exception as a real OS result. Do not treat zero checks as success.

**Root cause the note describes.** Timeouts, missing git, and unreadable paths can look like ordinary mismatches if they share an exit code with a content diff. Secret-bearing names can leak if the tool echoes the exception text.

**Design decision recorded there.** Content mismatch exits 1. Missing git, fixture setup failure, and secret-shaped output exit 3. Zero checks are not a pass. Synthetic timeouts stay labeled synthetic. A real symlink case that the OS would not create stays unverified.

**Implementation.** Private self-test. Not copied into this MIT tree in this publication.

**Verification.** The note records the self-test categories and says injected secrets were not printed. This session did not execute the tool.

**Remaining limits.** The note itself says real junctions, real permission errors, and other operating systems were not confirmed.

**Lesson.** Exit codes are part of the contract. A timeout is not a diff, and a tool that prints the secret it detected has failed even if it exits non-zero.

## F6. ReadEat and Notesnook

**Status:** public GitHub facts checked this session. Build and device claims `INSUFFICIENT_EVIDENCE`.

**Problem.** Personal reading and note clients need to track upstream licenses and behavior on foldable and pop-up Android windows without claiming upstream maintainership.

**Constraints.** GPL and AGPL obligations stay with those trees. Do not relicense them into this MIT repository. Do not count upstream history as this account's community.

**What is true in public.** The notesnook repository under this account is a fork of `streetwriters/notesnook`, GPL-3.0, zero stars. Pull request 10655 on the upstream repository was open and unmerged on 2026-12-07. ReadEat is public, AGPL-3.0, zero stars, not marked as a GitHub fork, one listed contributor, and no dependency-graph manifests. Private pull-request titles refer to a Readest version and foldable framing. Those builds were not reproduced here.

**Design decision.** Leave both public trees on their current licenses. Do not vendor them. Do not describe the open pull request as merged.

**Remaining limits.** No Android rebuild, no pin re-check, no statement that ReadEat's history is a clean fork record. GitHub's `isFork` flag is false; this session did not diff it against an upstream remote.

**Lesson.** A public fork is not an upstream contribution until the upstream project merges it. Inherited contributors are not this repository's community.

## F7. Workflowy attachment exporter

**Status:** `INSUFFICIENT_EVIDENCE`.

**Problem the directive named.** Export attachments from an Android share flow without writing an empty archive.

**What was found.** A private Kotlin repository exists. This session did not read an implementation or a failing test for a zero-byte archive.

**Decision.** Keep it private. Do not write a fictional root cause.

**Lesson.** A named bug is not a case study until the failing artifact is in hand.

## F8. Blog / DIAGOGE

**Status:** `REPORTED` for release blocked and for "do not take the production lease". `INSUFFICIENT_EVIDENCE` for geometry, motion consistency, and automated visual regression.

**Problem.** A visual site can be mid-change while a governance session is tempted to grab the same GPU lease or to call a pilot a release.

**Constraints recorded.** Release stays blocked. A dev session does not mutate the production lease. The coordinator stays shadow.

**What the notes support.** On 2026-12-06 the release-blocked flag was unchanged, a related work session was done rather than active, and the coordinator process was not running.

**What they do not support, in this publication.** A re-run of a 3D asset check or a visual diff. Those claims are left open.

**Lesson.** A blocked release is a successful control outcome when the evidence is not there. Clearing the flag to look finished is the failure mode.

## F9. Public reference gate

**Status:** `VERIFIED` in this session, for this repository only.

**Problem.** The lessons above were trapped in private notes.

**Design decision.** Write a new MIT implementation of the contract instead of publishing the private broker. Say so in the README.

**Verification.** `python -m unittest discover -s tests -v` — 14 tests, OK. `python examples/evidence_gate_demo.py` — exit 0, false completion refused, rejection held, lease refusal held, governed release accepted. Golden pin `e9acc8e3d4d633d8bdf10501970444605fb14b3335f5b0ca033021727b8faed7`.

**Remaining limits.** No sampler, no durable log, no agent process. See [docs/LIMITATIONS.md](docs/LIMITATIONS.md).

**Lesson.** A reference you can run is more useful than a private count you cannot show, and it does not inherit the private count.
