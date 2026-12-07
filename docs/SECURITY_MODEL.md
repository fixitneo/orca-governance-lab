# Security model

## In this repository

The library is an in-process state machine.

| Asset | How it is handled |
| --- | --- |
| Subject bytes | Hashed. Not executed |
| Receipts | Kept on the machine object. Hashes cover the body |
| Principal id | Compared as a string. Not a credential |
| Lease bit | Caller-supplied. No host measurement |
| Network | None |
| Files | Tests read the schema and the vector file in the repo. The library does not scan a disk |

Threats the tests actually cover:

- A worker marks work released without a verifier and a person
- A person approves a different revision, or approves before verification
- A receipt body changes after the hash was stored
- A predecessor link is broken
- A lease refusal is counted as a model failure or as a start

Threats this library does not cover:

- A hostile process on the same machine
- A stolen GitHub token
- A model that exfiltrates data through a tool the library does not have
- Sandbox escape from an agent runner

## Around this repository

Publication used a new git history. Private operational trees were not pushed and their visibility was not changed. Secret scanning for this publication is recorded in [SECURITY_AND_LICENSE_AUDIT.md](../SECURITY_AND_LICENSE_AUDIT.md).

The private stack has its own policy notes, including a refusal to treat a security bench failure as permission to enable automatic coding. Those notes stay private. The public fault classifier is the part that is safe to reuse: infrastructure failure and model failure are different classes, and a policy refusal is a third class.
