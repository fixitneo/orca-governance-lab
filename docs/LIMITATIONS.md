# Limitations

- The reference gate does not measure hardware, call a model, or talk to a broker.
- Receipts live in memory on one `ExecutionMachine`. There is no durable log, signature, or multi-writer lock yet.
- The principal id is a string comparison. It is not authentication.
- Canonical JSON covers objects this encoder accepts. It is not a general serialization format for arbitrary Python objects.
- Diagrams of the private system are only as strong as the notes read on 2026-12-07. Later private work may have moved. The diagrams say observed or partial for that reason.
- Private test totals, including the 173 passing development tests recorded on 2026-12-06, were not re-executed here.
- An older mention of 162 passing tests was not the figure in the checkpoint this session read. It is not repeated as a result.
- ReadEat and the notesnook fork are public under their existing licenses. This MIT repository does not include their code and does not maintain them.
- `personal_env_for_Yang` is public and has no license file. It is not an OSI dependency.
- No external merged pull request, dependent package count, or registry download total was found that would meet the Claude for Open Source maintainer thresholds. See [OSS_ELIGIBILITY_AUDIT.md](../OSS_ELIGIBILITY_AUDIT.md).
- The GitHub account used for that audit is younger than the two-year general requirement. No application was submitted to work around that.
