# ORCA system map

Checked 2026-12-07. "ORCA" here means a personal orchestration layer used to direct software work. It does not mean the GNOME screen reader of the same name, and it does not mean that every box below is one deployed product.

Edges use four labels:

- **reference** — implemented in this public repository
- **observed** — a private receipt or index recorded the connection, and this publication did not re-run it
- **partial** — something exists, and the same records say the connection is incomplete, shadowed, or not tested end to end
- **design** — intended, without a receipt that it is operating

No diagram below claims that every project and every agent session is integrated.

## 1. System of systems

```mermaid
flowchart TB
  human["Layer 0 Human principal<br/>intent, constraints, final approval"]
  mind["Layer 1 Cognitive layer<br/>architecture chat and a coordinator role"]
  orca["Layer 2 Coordination<br/>workspaces, assignment, handoff"]
  praxis["Layer 3 Resource governance<br/>broker, lease, policy, receipts"]
  agents["Layer 4 Execution agents<br/>Claude, Codex, Cursor, Copilot, Grok, local models"]
  products["Layer 5 Product work<br/>reader, notes, blog, tasks, research, media"]
  evidence["Layer 6 Evidence<br/>tests, audits, archive"]
  release["Layer 7 Release gate<br/>approve, reject, retry, roll back"]

  human -->|observed| mind
  mind -->|partial| orca
  orca -->|partial| praxis
  praxis -->|partial| agents
  agents -->|partial| products
  products -->|partial| evidence
  evidence -->|partial| release
  release -->|observed| human
  human -->|reference| ref["Public reference gate<br/>this repository"]
  ref -->|reference| release
```

What the records support: a human directs the work; a coordinator component exists and was recorded in shadow, and on 2026-12-06 its process was not running; a broker can refuse admission; product sessions continue beside that broker rather than all passing through one proven gate; the release decision is supposed to return to the human. The public reference gate models the last step. It is not plugged into the private broker.

## 2. Project dependency graph

```mermaid
flowchart LR
  human["Human principal"]
  coord["Coordinator shadow"]
  broker["Broker and lease"]
  gateway["Dot gateway loopback"]
  control["Project development control"]
  blog["Blog / DIAGOGE"]
  read["ReadEat public AGPL"]
  notes["notesnook public GPL fork"]
  tasks["Task OS private"]
  board["LocalBoard private"]
  research["Research platform private"]
  media["Media integration private"]
  pkm["PKM / wiki private"]
  env["personal_env public, no license file"]
  lab["orca-governance-lab reference"]

  human -->|observed| coord
  coord -->|partial| broker
  broker -->|partial| gateway
  gateway -->|partial| blog
  control -->|design| blog
  control -->|design| tasks
  board -->|partial| read
  notes -->|observed| human
  tasks -->|design| broker
  research -->|design| broker
  media -->|design| broker
  pkm -->|design| coord
  env -->|design| human
  lab -->|reference| human
```

ReadEat and the notesnook fork are public trees. They are not libraries that the other private projects import as a platform. personal_env is public and has no `LICENSE` file, so nothing else should depend on it as open source. The reference lab depends on no private package.

## 3. Multi-agent execution pipeline

```mermaid
flowchart TD
  intent["Human intent"] -->|observed| propose["Coordinator proposes work"]
  propose -->|partial| admit["Broker admission"]
  admit -->|observed refusal| stop["not_run<br/>do not call it pass"]
  admit -->|partial when admitted| agent["One execution agent"]
  agent -->|partial| diff["Workspace diff"]
  diff -->|reference in this repo| pin["Revision pin"]
  pin -->|reference| verify["Independent verifier"]
  verify -->|reference| humanOk["Human approval of that pin"]
  humanOk -->|reference| done["released"]
```

Agents actually used in the private work include Claude, Codex, Cursor, Copilot, Grok, and local Ollama models through an OpenCode-style runner. That list is usage, not a published adapter framework. This repository does not ship those adapters.

## 4. Session handoff lifecycle

```mermaid
stateDiagram-v2
  [*] --> Open: work accepted
  Open --> HandedOff: handoff record written
  HandedOff --> Continued: next actor loads revision and blockers
  Continued --> Blocked: evidence or resource missing
  Blocked --> Continued: blocker cleared
  Continued --> Closed: human closes or rejects
  Closed --> [*]
```

The public shape of a handoff is `schemas/session-handoff.schema.json`. Private session archives stay private. A handoff that copies a transcript, a token, or a local path does not meet the public schema. Continuity in the private system is partial: indexes and handoff notes exist, and they are not a single exported log a stranger can replay.

## 5. Resource broker and lease lifecycle

```mermaid
flowchart TD
  demand["Demand vector<br/>cpu, ram, vram, quota"] -->|observed| sample["Fresh observation within TTL"]
  sample -->|observed stale or blocked| hyst["Hysteresis publishes available 0"]
  hyst -->|observed| refuse["Broker refuses<br/>admitted false<br/>result REFUSED_BY_BROKER"]
  sample -->|design when fresh and above reserve| grant["Lease granted"]
  grant -->|partial| work["Work runs"]
  work -->|partial| releaseLease["Lease released"]
  refuse -->|reference analogue| model["Reference machine<br/>result not_run<br/>class policy_refusal"]
```

The private broker was recorded in shadow mode. Enforcement was not switched on. A refused audit is not run. The public model copies the *classification* of that refusal. It does not copy the broker and it does not lower a reserve to obtain a pass.

## 6. Verification and human approval

```mermaid
flowchart TD
  worker["Worker says success"] -->|reference| pending["evidence_pending"]
  pending -->|reference| independent["Verifier recomputes revision<br/>and required evidence names"]
  independent -->|reference fail| failed["failed<br/>revision_mismatch or evidence_missing"]
  independent -->|reference pass| verified["independently_verified"]
  verified -->|reference| human["Named principal<br/>same revision"]
  human -->|reference reject| rejected["rejected"]
  human -->|reference approve| approved["human_approved"]
  approved -->|reference| released["released"]
  worker -->|observed private gap| gap["Code tests reported green<br/>independent audit NOT_RUN"]
```

The private gap is the point of the project. A 2026-12-06 checkpoint recorded passing tests in a development tree and, in the same note, an independent audit that did not run. Those are different states. The reference machine will not collapse them.

## 7. Failure recovery and reconciliation

```mermaid
flowchart TD
  fault["Fault"] --> kind{"class"}
  kind -->|policy_refusal| wait["Leave subject contracted<br/>retry only when observation is fresh"]
  kind -->|infrastructure| fixHarness["Fix the harness<br/>do not score the model"]
  kind -->|model| modelFail["Record model failure<br/>do not flip policy to hide it"]
  kind -->|revision_mismatch| repin["Stop. Three identities are not one pin"]
  kind -->|human_rejection| stopHuman["rejected"]
  wait -->|reference| rollbackOk["Human may roll back<br/>after fail, reject, or release"]
  fixHarness --> rollbackOk
  modelFail --> rollbackOk
  repin --> rollbackOk
  stopHuman --> rollbackOk
```

Private reconciliation that was recorded and not re-run here: package identity was split across a dirty tree, a live package id, and a coordinator package root; a lease history window dropped rows and the missing rows were not invented; a gateway lock test failed once and passed on the next run. None of those were "fixed" by publishing this repository.

## 8. Cognitive escalation

```mermaid
flowchart TD
  local["Local model task"] -->|observed score too low or policy denies class| deny["Stay denied<br/>test_authoring denied<br/>auto-coding off where policy says so"]
  deny -->|design| larger["Escalate the question<br/>not the permissions"]
  larger -->|partial| humanGate["Human decides whether a stronger agent may run"]
  humanGate -->|observed| brokerGate["Broker may still refuse resources"]
  brokerGate -->|reference rule| noBypass["Refusal is not_run<br/>do not weaken the reserve in code to force a pass"]
```

Escalation of a hard question to a stronger model is allowed only as a new admission. It is not a bypass of the lease, and it is not permission for a denied task class.

## 9. Development feedback loop

```mermaid
flowchart LR
  change["Change in a product tree"] -->|partial| tests["Tests or self-tests"]
  tests -->|observed| receipt["Receipt says pass, fail, or not_run"]
  receipt -->|partial| audit["Independent audit"]
  audit -->|observed not_run| blocked["Release stays blocked"]
  audit -->|reference when modeled here| human["Human approval"]
  human -->|design| upstream["Upstream contribution<br/>only when there is a real fix"]
  blocked -->|observed| change
```

The loop is the maintenance plan in [SIX_MONTH_OSS_ROADMAP.md](SIX_MONTH_OSS_ROADMAP.md). A public repository starts the reference part of the loop. It does not close the private audit that was not run.

## Layer notes

### Layer 0 — Human principal

Vision, priority, and final approval sit with the person. The reference API takes a `principal_id` and refuses a different caller. That is a model of authority, not an authentication system.

### Layer 1 — Cognitive and management

Architecture conversations and a coordinator role exist in the private workflow. On the 2026-12-06 occupancy note the coordinator process was not running and its hook remained shadow. Treat "the coordinator is in charge right now" as partial, not as a live fact.

### Layer 2 — Coordination

Private indexes list many project trees, local and remote. Workspaces and handoff notes exist. They are not published, and they are not one session bus.

### Layer 3 — Governance

Broker, scheduler, policy, lease, and receipts exist as private code and notes. The mode recorded on 2026-12-06 was shadow. A bounded enforce pilot was waiting on the independent audit and on a person. This publication does not flip that switch.

### Layer 4 — Execution agents

The agents named in the pipeline are tools the private work has used. Capability policy for local models was recorded separately from the public package. This repository's fault classifier is the reusable piece of that lesson.

### Layer 5 — Product ecosystem

See [COMPLETE_PROJECT_INVENTORY.md](COMPLETE_PROJECT_INVENTORY.md). Product work is mostly private. Two public trees, ReadEat and a notesnook fork, are applications with upstream licenses, not the governance layer.

### Layer 6 — Evidence

Private receipts, tests, and a session archive exist. The archive stays private. Public evidence for *this* repository is the unit tests, the example, and the ledger statuses. A private test count is reported, not re-verified here.

### Layer 7 — Release governance

Approve, reject, retry, and roll back are states in the reference machine. In the private site work, a release-blocked flag was recorded and was not cleared by the notes read for this publication.
