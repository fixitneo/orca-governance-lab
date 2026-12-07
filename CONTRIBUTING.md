# Contributing

Issues and pull requests are welcome when they make the reference contract easier to implement correctly or harder to satisfy by accident.

## Ground rules

- Do not open a pull request that adds credentials, session transcripts, private archives, local user paths, or operational configuration from a private system.
- Do not present new reference code as a trace of a private production run. If a change is motivated by a private incident, describe the mechanism and mark unpublished numbers as reported.
- Do not add a dependency unless the standard library cannot express the behavior. The current tests run with `python -m unittest` and no installer.
- Keep the license MIT. Do not copy GPL, AGPL, or unlicensed code into this tree.
- A worker-facing API that can mark a subject `released` without a verifier pass and a human decision bound to the same revision is a defect, not a feature.

## Checks

From the repository root, on Python 3.11 or newer:

```bash
python -m unittest discover -s tests -v
python examples/evidence_gate_demo.py
```

The same commands run in GitHub Actions on Ubuntu and Windows.

## Scope that belongs here

- Receipt and handoff schema changes, with a migration note in [CHANGELOG.md](CHANGELOG.md)
- State-machine transitions, especially refusal and rollback
- Tests for tampered revisions, missing evidence, and false completion
- Documentation that distinguishes this reference model from private systems

## Scope that does not belong here

- Turning on enforcement in anyone's private broker
- Publishing a private repository by changing its visibility
- Manufactured GitHub activity

## Review

A maintainer reads the diff. CI is evidence about the tests, not a substitute for that reading. The human release gate inside the library is a model of that idea, not the review process for this repository.
