# OSS eligibility audit

Audit date: 2026-12-07.

Official sources read that day:

- Program page: https://claude.com/contact-sales/claude-for-oss
- Program terms: https://www.anthropic.com/claude-for-oss-terms

The terms control. The program page's "apply anyway" sentence is the discretionary Ecosystem Impact Track in section 2.2. Section 2 says an applicant must meet section 2.1 or 2.2 **and** every general requirement in section 2.3. Section 2.2 does not waive section 2.3.

Account audited: `fixitneo`, the account named in the publication directive. No other GitHub identity was verified. `gh auth status` showed that account active.

## Verdict

**INELIGIBLE**

The failing general requirement is enough on its own. The unmet maintainer thresholds are recorded so a later reader does not treat a new repository as if it had closed the gap.

## Section 2.3 general requirements

| Requirement | Result | Evidence |
| --- | --- | --- |
| Natural person | Not independently proven | The application would be personal. Not the basis of this verdict |
| Age of majority | Not independently checked | Not the basis of this verdict |
| Residence where Claude.ai is offered, and not sanctions-restricted | Not re-checked against the supported-regions list in this session | Stated location is South Korea. Not the basis of this verdict |
| GitHub account in good standing, at least two years old | **Not met** | `created_at` `2026-09-28T10:24:08Z`. Age on the audit date: 70 days |
| Public OSS activity in the prior 90 days | Met | Public pushes in November 2026 on ReadEat, the notesnook fork, and personal_env_for_Yang. This does not cure the age miss |
| Maintain or contribute to at least one OSI-licensed project | Partially met | GPL-3.0 fork and AGPL-3.0 ReadEat are OSI licenses. personal_env has no LICENSE file and does not count. Partial satisfaction does not cure the age miss |
| Not an Anthropic employee or household member | No contrary evidence | Not investigated beyond the absence of any such claim |

## Section 2.1 maintainer track

| Criterion | Result | Evidence |
| --- | --- | --- |
| 500 or more dependent repositories, or 100 or more dependent packages | **Not met** | No registry package under this account was established. ReadEat dependency-graph manifests `totalCount` 0. Stars 0 on the three public repositories |
| 200,000 or more combined monthly downloads | **Not met** | No npm, PyPI, crates, RubyGems, or similar package identity was found for this account in this audit |
| Listed committer on a recognized foundation or language project | **Not met** | No such listing was found |
| 100 or more pull requests merged into repositories the applicant does not own, prior 12 months | **Not met** | `gh search prs --author=fixitneo --merged` returned 26, all in `fixitneo/*`. External merged count in that result: 0 |
| 20 or more unique external contributors with merged pull requests on a repository the applicant maintains, prior 12 months | **Not met** | Public repositories show the owner as the only original contributor, or, for the notesnook fork, upstream authors inherited with the fork. Those upstream authors are not counted. The spirit clause in section 2.1 would discount that counting even if someone tried it |
| OpenSSF criticality score at or above 0.4 | **Insufficient evidence for a precise score; not claimed as met** | No published score was retrieved. The public inputs (new repositories, 0 stars, 0 forks) are not a basis for claiming 0.4 |

Section 2.1 also says trivial, duplicative, automated, or inflated activity can be discounted. This audit does not add activity in order to move a number.

## Section 2.2 ecosystem impact

**Not met.**

The track asks for a project the ecosystem meaningfully depends on: downstream dependents, breadth of use, criticality, and the applicant's role. The public trees are a new unlicensed bootstrap, a zero-star AGPL application repository, and a zero-star GPL fork with one unmerged upstream pull request. Private test counts and private session volume are not downstream dependence. A repository created for this audit is not dependence either.

## Public repository snapshot

| Repository | Visibility | License | Fork | Stars | Notes |
| --- | --- | --- | --- | --- | --- |
| personal_env_for_Yang | public | none in root listing | no | 0 | Not an OSI release |
| ReadEat | public | AGPL-3.0 | GitHub `isFork` false | 0 | Not vendored here |
| notesnook | public | GPL-3.0 | fork of streetwriters/notesnook | 0 | Upstream PR 10655 open, not merged |
| orca-governance-lab | created by this work | MIT | no | new | Reference gate. Not impact evidence |

Private repositories were listed through the authenticated API for the audit and were not made public. Their names are not repeated here.

## Pull request that is real and still open

https://github.com/streetwriters/notesnook/pull/10655

Author `fixitneo`. Title: mobile: fix layout in Android pop-up/freeform windows. `mergedAt` null. State open on 2026-12-07. This is one genuine upstream attempt. It is not 100 merged pull requests.

## Application decision

**Not submitted.**

Reasons:

1. Section 2.3 account age is not met, so the terms say the applicant is not in the set that may be considered.
2. Filing through the program form would be an application. Section 3.1 says a later duplicate may be disregarded. Spending the attempt on a known-ineligible filing is the wrong move, and section 7 treats false or misleading eligibility claims as grounds for disqualification.
3. The form requires GitHub sign-in. There is no separate verified mailbox for a non-application question. No address was guessed.

The draft text, kept so it cannot be mistaken for a submitted form, is [ANTHROPIC_APPLICATION_FINAL.md](ANTHROPIC_APPLICATION_FINAL.md).

## What would change the verdict

A later audit would need an account that meets the two-year rule then in force, plus either a real section 2.1 threshold or a section 2.2 project that other people actually depend on. Merged upstream work, external contributors, and registry use would be the evidence. Stars purchased or generated, empty pull requests, and inherited fork contributors would not.
