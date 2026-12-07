# Security policy

## Scope

This repository is a local reference library. It hashes JSON, stores receipts in memory, and refuses illegal transitions. It does not open sockets, read environment secrets, or execute a model.

The private orchestration stack that motivated the design is out of scope. Please do not send its databases, tokens, lease files, or session logs to this tracker.

## Reporting

Use [GitHub private vulnerability reporting](https://github.com/fixitneo/orca-governance-lab/security/advisories/new) for a problem in this repository. If that page is unavailable, open a public issue that describes the impact without a proof that embeds secrets.

## What a useful report includes

- The transition you expected to be refused
- The state and receipt chain you can produce with the public tests
- Whether the failure is a hash mismatch, a false release, or a crash

## What not to include

- API keys, tokens, cookies, or signing keys
- Private transcripts or copies of private repositories
- Internal hostnames, tunnel names, or local account paths

## Supported versions

| Version | Status |
| --- | --- |
| 0.1.x | Accepted for reports |
