# Research artifact roadmap

This is the build order for artifacts the study can actually ship. It does not depend on a grant. A grant only changes how many model families fit in the log.

v0.1.0 stays the public baseline. New artifacts get new tags. Do not retag `v0.1.0`.

## Now (already public)

- Reference gate, tests, example, schemas.
- This proposal, protocol, budget, and grant tracker.

## Artifact 1 — Task bundle (`datasets/`)

- 30 licensed tasks or a documented smaller pilot.
- Oracle commands that are not LLMs.
- `MANIFEST.json` with a bundle pin.
- **Exit.** `NOT_RUN` until the files exist in the tree.

## Artifact 2 — Harness (`src/orca_governance` or `harness/`)

- Runs one task under arms A, B, C.
- Writes the trial JSON from the protocol.
- Cannot set `released` from a worker string.
- **Exit.** A dry run on one fixture task with a fake worker, no paid API.

## Artifact 3 — First protocol run

- Fill trial JSON for the frozen bundle.
- Publish FCR only if \(|S| > 0\) and the hidden Arm C checks actually ran.
- Empty cells stay `NOT_RUN`.
- **Exit.** A tagged `data` release with logs, not a blog number.

## Artifact 4 — Session-recovery pack

- Handoff records that match `schemas/session-handoff.schema.json`.
- A resume script that is given the record and not the chat.
- **Exit.** RQ6 table or `NOT_RUN`.

## Artifact 5 — Public demo

- Optional Hugging Face Space **after** Artifact 2 works locally.
- Only then is a Community GPU grant in scope.
- **Exit.** A Space URL, or no Space.

## Artifact 6 — Report

- Methods, n, FCR, disagreements, limitations.
- Private PRAXIS numbers remain `REPORTED` unless re-run under a public protocol.

## Six calendar months, grant or not

Matches [SIX_MONTH_OSS_ROADMAP.md](../SIX_MONTH_OSS_ROADMAP.md) without replacing it.

| Month | Artifact |
| --- | --- |
| 1 | Bundle draft and harness dry run |
| 2 | First protocol run on a pilot n |
| 3 | Stale-evidence planted subset and attribution audit |
| 4 | Second model family only if credits exist |
| 5 | Session-recovery pack; optional Space |
| 6 | Report tagged with the data release |

## Non-artifacts

- Inflated stars or fake dependents.
- A leaderboard with no log.
- Relicensing the GPL notesnook fork into this MIT tree.
