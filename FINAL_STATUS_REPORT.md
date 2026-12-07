# Final status

Date: 2026-12-07.

## Result

The public repository is https://github.com/fixitneo/orca-governance-lab. It is public. Tag `v0.1.0` is https://github.com/fixitneo/orca-governance-lab/releases/tag/v0.1.0 and points at `881ee119ae637cc93c30098a066488de38a3524b`.

CI for that commit succeeded on Ubuntu and Windows, Python 3.11 and 3.13: https://github.com/fixitneo/orca-governance-lab/actions/runs/47786277089.

Local check before the push: 14 unittest methods, OK, and `python examples/evidence_gate_demo.py` exited 0.

Eligibility: **INELIGIBLE**. Application: **NOT SUBMITTED**.

The profile README is https://github.com/fixitneo/fixitneo. It lists only public repositories.

## Published component

An MIT reference implementation, written for this release and not copied from the private broker:

- canonical JSON revision pins
- hashed receipt chain
- state machine that cannot release on a worker claim
- human decision bound to the principal and the revision
- lease refusal recorded as `not_run` / `policy_refusal`
- infrastructure versus model fault classification
- schemas, tests, and a deterministic example

## Private material

Session archives, the live broker, lease files, environment files, and signing material stayed out of the new history. Private repository visibility was not changed. Enforcement was not switched on.

## Tests versus reported history

| Claim | Status |
| --- | --- |
| 14 public tests and the example | VERIFIED, this session and CI |
| 173 private development tests and 31 gateway tests on 2026-12-06 | REPORTED, not re-run |
| Independent audit G08 | NOT_RUN in the private notes, and not run here |
| Backup hash rehearsal, Workflowy zero-byte archive, DIAGOGE visual regression | INSUFFICIENT_EVIDENCE |

The figure 162 was not the count in the checkpoint this session read. It is not used.

## Eligibility, short form

Account `fixitneo` was created 2026-09-28. The terms require two years, plus a maintainer or ecosystem-impact track. The account was 70 days old. Merged pull requests into other people's repositories in the search result: 0. Upstream notesnook pull request 10655 is open, not merged. Stars on the pre-existing public repositories: 0. No dependents or download totals were established. A new repository does not create that impact. Details: [OSS_ELIGIBILITY_AUDIT.md](OSS_ELIGIBILITY_AUDIT.md).

The program form was not opened. GitHub OAuth would be required, and submitting would be an application. No contact email was guessed. Draft: [ANTHROPIC_CONTACT_EMAIL.md](ANTHROPIC_CONTACT_EMAIL.md), status NOT SENT.

## Application text

The form fields below are the final English draft. They are not submitted. Field 1 is 411 words. Field 2 is the use description. Field 3 is identity context the terms do not define as its own box.

### Field 1 — Why you qualify

I am not eligible under the current Claude for Open Source Terms, and this text is not a submitted application.

Section 2.3 requires a GitHub account in good standing that is at least two years old, together with either the Maintainer Track or the Ecosystem Impact Track. The account fixitneo was created on 2026-09-28. On 2026-12-07 it was seventy days old. The program page invites an explanation when the numeric thresholds are missed. The terms still require every general condition in section 2.3. I am not asking for a waiver, and I am not filing the form.

The maintainer numbers are also unmet. On that date the public repositories were personal_env_for_Yang, which has no LICENSE file; ReadEat, under AGPL-3.0, with zero stars, and not recorded as a GitHub fork; and a GPL-3.0 fork of streetwriters/notesnook, also with zero stars. A search of merged pull requests I authored returned twenty-six, all in repositories I own. None were merged into a repository someone else owns. Pull request 10655 to streetwriters/notesnook, a layout fix for Android pop-up windows, was open and unmerged. I did not find dependent repositories, registry download totals, or a published OpenSSF criticality score at or above 0.4. Names on the notesnook fork include upstream authors from the forked history. I do not count them as external contributors to my fork.

There is a private body of engineering work. It includes a shadow resource broker that can refuse an audit, a written rule that a refused job is not a pass, and product trees for reading, notes, tasks, research, and a site whose release was blocked. A 2026-12-06 checkpoint recorded 173 passing tests in a private development tree and 31 in a gateway slice. The independent audit in that same checkpoint did not run. Those facts are internal development. They are not evidence that the open-source ecosystem depends on me.

The new public repository orca-governance-lab is an MIT reference model of a rule I want to keep. A worker cannot release its own change. Release requires a recomputed revision pin and a human decision on that pin. A refused lease is recorded as not run. The repository is not the private broker. Creating it does not satisfy section 2.1 or section 2.2. If later evidence shows real downstream use, or enough merged work in other people's repositories, I can apply under the terms then in force.

### Field 2 — How the subscription would be used

If I were eligible, six months of Claude Ultra would be review time, not a substitute for the gate. I am an independent student builder on one workstation. I would use the subscription for architecture review of the public reference gate, for security and regression tests I can publish, for a harness that keeps infrastructure failures distinct from model failures, and for small upstream fixes such as the open notesnook pop-up layout change. I would not use it to manufacture activity, to publish private session logs, or to turn a private broker's enforcement on. The six-month public plan is the same plan I will follow without the subscription: extract only clean components, publish an evaluation harness with scores I actually re-run, document resource admission without bypassing refusals, land real upstream fixes, and write a report that still labels anything I did not re-run.

### Field 3 — Other information

Junhee Choi. AI Semiconductor Engineering, Yonsei University, South Korea. Independent systems builder. GitHub: https://github.com/fixitneo. Portfolio: https://for-jun.com. Flagship public repository: https://github.com/fixitneo/orca-governance-lab. Existing public work: GPL-3.0 fork of streetwriters/notesnook, upstream pull request 10655 still open; ReadEat, public AGPL-3.0, no recorded fork relationship and no dependents found in this audit; personal_env_for_Yang, public and unlicensed, not offered as an OSI project.

## Unresolved

- GitHub account age blocks the program until 2028-09-28 under the terms read on 2026-12-07, unless those terms change.
- G08 remains not run. Shadow mode and enforcement-off were left as recorded.
- personal_env has no license. It was not given one in this pass.
- Notesnook pull request 10655 is still open.
- Backup rehearsal, the attachment exporter, and visual regression were not reproduced.
- The Anthropic form's repository picker was not opened, because the form is the application and the account is ineligible.
- The reference gate has no durable log and no real resource sampler.

## Next execution

1. Leave the application unsent.
2. If Notesnook maintainers review pull request 10655, respond on the merits or close it. Do not open filler pull requests.
3. Add a license to personal_env only after a dedicated secret review of that tree.
4. Build the month-2 evaluation harness in public, and re-run any score before publishing it.
5. Keep private repository visibility unchanged until a clean extraction exists.
