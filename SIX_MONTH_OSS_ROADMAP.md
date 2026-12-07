# Six-month roadmap

This plan is the maintenance plan for the public reference work. It does not depend on a complimentary model subscription. A subscription would add review time. It would not change the rule that unreleased private evidence stays labeled reported.

The private broker's enforcement switch is not a milestone. That switch stays where the private notes left it: off, until an admitted independent audit and a person say otherwise.

## Month 1 — Public component extraction

Keep this reference gate installable as a copy of the repository and a Python 3.11 standard library. Extract a further component only when its license is known, its history is new or fully reviewed, and a secret scan is clean. Do not flip a private repository to public to save time.

## Month 2 — Agent evaluation harness

Publish a small harness that scores a coding agent on fixed tasks and records infrastructure failures separately from model failures. The December 2026 private scores stay `REPORTED` until this harness, or the old one, is re-run and the logs can be published without transcripts that contain private paths.

## Month 3 — Resource and execution governance

Extend the public contract with a durable receipt log and a documented lease lifecycle that still treats refusal as `not_run`. Do not embed host credentials or a live broker URL. If the private broker is mentioned, cite it as an external system the tests do not call.

## Month 4 — Upstream contributions

Pursue real fixes in projects this work actually uses. The open notesnook pop-up layout pull request is the current example: respond to review, or close it if the maintainers want a different approach. Do not open cosmetic pull requests to manufacture a count toward any grant threshold.

## Month 5 — Integration and developer adoption

Add examples that show a caller supplying a lease bit and reading a refusal. Invite review. Count adoption as issues, downstream repositories, and merged external contributions. Do not count clones performed by the maintainer.

## Month 6 — Reproducible report and maintenance

Publish a short report of what was re-run, what failed, and what stayed private. Leave the reference gate tested on the CI workflow already in this repository. Archive or narrow any experiment that has no user and no test.

## Explicit non-goals

- Inflating stars, dependents, or contributor graphs
- Publishing the session archive
- Enabling private enforcement from this public tree
- Relicensing the GPL fork or the AGPL reader into MIT
