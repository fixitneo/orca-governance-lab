# Roadmap

The six-month plan is [SIX_MONTH_OSS_ROADMAP.md](SIX_MONTH_OSS_ROADMAP.md). It is a maintenance plan for this reference repository. It does not turn on enforcement in any private broker, and it does not treat a future grant as the condition for doing the work.

Near-term code gaps, in order:

1. Durable receipt log with the same hash chain the in-memory machine already uses.
2. A published evaluation harness that separates infrastructure faults from model faults.
3. Examples that fail closed when the caller supplies a refused lease.
