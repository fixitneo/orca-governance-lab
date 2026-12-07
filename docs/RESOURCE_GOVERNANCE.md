# Resource governance

The public machine has one resource hook: `request_lease(granted, observation)`. The boolean is supplied by the caller. If it is false, `start` records `not_run` and `policy_refusal` and leaves the subject contracted.

That hook exists so tests can show a refusal without pretending to measure a computer. There is no sampler, no hysteresis window, and no GPU file in this repository.

## What the private notes recorded

These points are `REPORTED`. They were not reproduced here.

- The broker mode in the 2026-12-06 checkpoint was shadow. Production enforcement was not switched on.
- Audit admission `G08-reaudit-r3` returned `admitted: false` with reasons on CPU and RAM, while the note's Codex 5-hour window showed 0 percent used. Result string: `REFUSED_BY_BROKER`.
- A later read-only diagnosis said hysteresis was publishing available capacity as 0, and that a fresh sample was above the reserve. The written instruction was not to lower the reserve to obtain a pass.
- A 2026-12-07 local-agent receipt recorded a refusal with stale CPU and RAM observations and an incomplete quota demand. No reservation was written.
- Lease history was described as a short window that dropped displaced holds. The note says missing rows were not reconstructed.

## Rule carried into the reference model

A refusal is a result. It is not a license to edit the policy until the result changes, and it is not a model score. Retry belongs to a later observation, which this library does not fabricate.
