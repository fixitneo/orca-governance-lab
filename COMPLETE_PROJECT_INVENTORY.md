# Complete project inventory

Checked 2026-12-07. This is a control-loop inventory, not a catalog of introductions. The loop is: a person sets intent, a coordinator may propose work, a broker may admit or refuse resources, an agent may edit a tree, and release requires evidence plus the person. Most product trees are private and are not on one proven instance of that loop.

Labels: **reference** means this public repository. **reported** means a private note or a public GitHub response was read and not re-run. **private** means the tree stays unpublished. Local paths, tunnel names, tokens, and signing material are omitted on purpose.

## How the pieces actually connect

The human principal is the only node every effort shares. A private coordinator exists and was recorded in shadow; an occupancy note on 2026-12-06 said its process was not running. A private broker can refuse admission and was also in shadow, with enforcement not switched on. A loopback gateway sits next to that broker; its live end-to-end path was not tested. Product sessions for a site, a reader, notes, tasks, research, and media have their own repositories. They do not import this governance package, because this package did not exist as a public library before this publication. Publishing it does not wire them together.

Public trees a stranger can open today are this repository, a GPL-3.0 fork of Notesnook, an AGPL-3.0 repository named ReadEat, and `personal_env_for_Yang`, which has no license file and therefore is not a clean dependency. Everything else below stays private until a separate extraction passes a license and secret review. Visibility of those private repositories was not changed.

## Governance plane

### Human principal

- Problem: generated edits were being treated as finished work.
- Purpose: keep final approval with a person.
- Technical shape: in this repository, a principal id and a revision-bound decision. Privately, the same role is a person reading receipts.
- Depends on: nothing.
- Agents: the person, not a model.
- Implemented: the reference check in `ExecutionMachine.human_decide`.
- Failures: none re-run privately for this file.
- Open: the string id is not authentication.
- Reuse: yes, as a contract.
- Publish: this repository. MIT.
- Evidence: unit tests, status `VERIFIED` for the reference check only.

### Coordinator

- Problem: many agents and trees, no single place that states who is allowed to run.
- Purpose: propose and hand off work.
- Technical shape: a private Python coordinator. Reported mode shadow.
- Depends on: human intent; intended to call the broker.
- Agents: the coordinator role has been aimed at a chat-based planner plus the local component. The component was not running in the 2026-12-06 occupancy note.
- Implemented: partial, private.
- Failures: process not running; hook left in shadow. Reported.
- Open: not a live control plane.
- Reuse: the handoff schema in this repository, not the private process.
- Publish: no.
- Evidence: reported occupancy note. Not re-executed.

### Broker, lease, and policy

- Problem: tests and agent self-reports were easier to green than an independent run on a pinned package.
- Purpose: admit work only when resource observations and policy allow it, and record refusals.
- Technical shape: private service, shadow mode, separate from this package.
- Depends on: host observations and a package pin. Both were recorded as unreliable on 2026-12-06: stale or hysteresis-zero observations, and more than one package identity.
- Agents: the broker is not a coding agent. It gates them.
- Implemented: private code and receipts. Public analogue is `request_lease` plus `policy_refusal`.
- Failures: independent audit refused; history window dropped lease rows; enforce not enabled. Reported. See the case studies.
- Open: audit not run; enforce not approved.
- Reuse: the refusal classification, not the private database.
- Publish: reference classification only. The broker tree is dirty, operational, and was not licensed for publication.
- Evidence: reported receipts. Status `NOT_RUN` for the audit itself.

### Dot gateway

- Problem: a planner needed a narrow way to submit work without becoming the broker.
- Purpose: loopback submission, with human approval that chat text cannot forge.
- Technical shape: private HTTP service and SQLite store. Reported integration test used a temporary database.
- Depends on: the broker and coordinator for a real worker id.
- Implemented: private. Ready and waiting states exist.
- Failures: ready is not a worker id; one lock test flaked; native end-to-end not tested. Reported.
- Publish: no, not in this extraction. The receipt schema is the public piece.

### Session archive and indexes

- Problem: work moved across chats and checkouts.
- Purpose: a private archive and a document index of project trees.
- Technical shape: private GitHub repository plus a local index. The index is a map of locations, not a second copy of product code.
- Publish: no. Transcripts stay private.
- Evidence: the index lists the product names below. Contents were not exported.

### Project development control

- Problem: many local checkouts drift from the branch a note claims they match.
- Purpose: compare a registry to git state, fail closed, and avoid printing secrets from names.
- Technical shape: private Python self-test. A 2026-11-23 note describes synthetic timeouts, exit code 3 when git or the fixture is missing, and a rule that zero checks are not a pass.
- Depends on: git, not on the broker.
- Failures reported in that note: a real symlink case was unverified where the OS refused link creation. Synthetic failures were not promoted to OS proof.
- Publish: not in this repository. A later extraction is possible only after a fresh secret and license pass. Status of a public copy: not done.

## Product plane

### ReadEat

- Problem: a personal reading app based on upstream reader work, including Android behavior.
- Public facts: repository `fixitneo/ReadEat`, created 2026-11-07, AGPL-3.0, `isFork` false, 0 stars, 0 forks, one contributor (`fixitneo`), dependency-graph manifests count 0.
- Depends on: its own tree. Private pull-request titles elsewhere refer to a Readest version pin and foldable layout. Those titles were not rebuilt here.
- Agents: private development sessions. Not a public adapter.
- Publish: already public under AGPL. Not copied into this MIT tree. Not evidence of upstream maintainership.
- Evidence: GitHub API, this session. No Android build was reproduced. `INSUFFICIENT_EVIDENCE` for reproducibility claims.

### Notesnook fork and private personal tree

- Public facts: `fixitneo/notesnook` is a fork of `streetwriters/notesnook`, GPL-3.0, 0 stars. Upstream pull request 10655, "mobile: fix layout in Android pop-up/freeform windows", was open on 2026-12-07 and not merged.
- Contributor list on the fork includes upstream authors because the history was forked. They are not counted as external contributors to the fork.
- A separate private personal tree exists and stays private.
- Publish: the fork is already public under GPL. Its code is not vendored here.

### personal_env_for_Yang

- Public facts: public, created 2026-11-30, Python, 0 stars, no `LICENSE` file in the repository root listing.
- Purpose recorded elsewhere: a portable bootstrap for a personal local environment. The live desktop services are a different, private stack and are not this repository.
- Publish: already public, but unlicensed. Do not reuse it as MIT or as an OSI dependency until a license is added by the author after a secret review. This publication did not add one, because a license change should not be applied blindly to code this session did not fully re-audit.

### Blog / DIAGOGE

- Problem: a visual site with motion and 3D constraints, where a broken release should stay blocked.
- State: private. A 2026-12-06 checkpoint says release blocked. The same day's occupancy note says the dev session did not take a production GPU lease.
- Publish: no. Media assets were not inspected for redistribution and are not included.
- Evidence: `REPORTED` for the blocked flag. `INSUFFICIENT_EVIDENCE` for geometry and visual-regression claims beyond that flag. No visual suite was re-run.

### Task OS, including backup and restore

- Problem: a private task product, with a backup-and-restore workstream in the document index.
- Technical shape: private Kotlin repository, plus local worktrees named for sync, widgets, and backup.
- Publish: no.
- Evidence: the backup workstream is indexed with design notes and one verification note. This session did not open that verification note. Hash-manifest and recovery-rehearsal claims are `INSUFFICIENT_EVIDENCE`.

### LocalBoard, research platform, media integration, PKM wiki, gantt, hub, meta, workspace, full-commander

- These are private repositories or local trees in the same index. Languages reported by GitHub for some of them include Rust, TypeScript, Kotlin, and JavaScript. Descriptions in the owner API are thin or empty.
- Role in the loop: product or knowledge work that a coordinator might schedule. No receipt was found that they all call the broker.
- Publish: no.
- Evidence: names and visibility from the owner API and the private index. Behavior of each tree was not re-tested. `INSUFFICIENT_EVIDENCE` for feature-level claims not opened in this session.

### Workflowy attachment exporter

- A private Kotlin repository exists. A local directory for an exporter was present and did not yield readable project files to this session.
- Android share, storage access, and zero-byte archive claims are `INSUFFICIENT_EVIDENCE`.
- Publish: no.

### Desktop notification stack

- A private local assistant stack exists for notifications and desktop actions. It contains environment files and was not read for secrets and not published.
- It is not the public `personal_env` tree. Treat them as related in purpose and separate in what may be cloned.

### Reference lab (this repository)

- Problem: the loop above was real as notes and private code, and unusable by anyone else.
- Purpose: a small executable contract for pins, receipts, refusal, and human release.
- Depends on: Python 3.11+ standard library only.
- Implemented: see the README.
- Failures covered by tests: false completion, tamper, missing evidence, wrong principal, early approval, lease refusal, rollback.
- Open: no durable log, no real resource sampler, no agent adapters.
- Publish: yes. MIT. New history.

## Explicitly not published

Session archives, live broker databases, lease files, signing keys, environment files, personal notes, copyrighted media, and any tree whose license was unclear. Private repository visibility was left as it was.
