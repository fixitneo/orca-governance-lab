# Changelog

## Unreleased

- Added `research/` proposal, experiment protocol, grant survey, and unsent application drafts. No empirical study was run. v0.1.0 code and tag are unchanged.

## 0.1.0 — 2026-12-07

First public release of the reference gate.

- Canonical JSON revision pins and a frozen receipt chain
- An execution state machine that cannot release on a worker claim
- Human approval bound to the principal and the revision
- Lease refusal recorded as `not_run` / `policy_refusal`
- Separate infrastructure and model fault classes
- Unit tests and a deterministic example
- Public architecture and case-study notes that keep reported private results separate from tests re-run in this repository

This version does not include the private broker, its database, or its tests.
