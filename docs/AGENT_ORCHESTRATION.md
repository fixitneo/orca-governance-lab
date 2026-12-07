# Agent orchestration

Orchestration, in the private work, means choosing a workspace, an agent, and a task class, then keeping the result attached to a revision. This repository does not assign live agents. It specifies the record those agents would have to leave.

## Recorded private behavior

Status: `REPORTED` unless noted.

- Several coding agents have been used on different product trees: Claude, Codex, Cursor, Copilot, Grok, and local models. That is a history of use, not a registry with tested adapters in this repo.
- Local model policy distinguished task classes. A recorded policy allowed a larger local model a narrow coding set, kept another model off automatic coding after a security score below the cutoff, and kept an 8B model inference-only. `test_authoring` stayed denied.
- The coordinator was a separate component. On 2026-12-06 it was described as shadow, and an occupancy note said the process was not running.
- A loopback gateway could accept work into states that mean ready or waiting. The defect note says those states are not a coordinator worker id. Live end-to-end dispatch was `NOT_TESTED`.

## Public contract

An agent that wants to be orchestrated by the reference gate would have to:

1. Accept a subject document and return edits without declaring them released.
2. Attach evidence items by name and digest.
3. Tolerate `not_run` when a surrounding policy refuses resources.
4. Accept that a later verifier may fail the same subject for a pin mismatch.

No agent binary is bundled. Adding one is a later roadmap item, and only with a license and a test that still cannot self-release.
