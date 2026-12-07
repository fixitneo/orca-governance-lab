# Grant application tracker

**Rule.** One live application per program. Do not resubmit to speed review. Claude for Open Source remains unsent.

**Updated.** 2026-12-07.

| ID | Program | Verdict | Packet | Submitted | Blocker | Next |
| --- | --- | --- | --- | --- | --- | --- |
| G-OAI-CODEX | OpenAI Codex for Open Source | POTENTIALLY_ELIGIBLE | READY | no | Terms + Turnstile + ChatGPT email | User submit or wait until the repo has a longer public maintenance record |
| G-OAI-RAP | OpenAI Researcher Access Program | POTENTIALLY_ELIGIBLE | READY | no | SurveyMonkey Apply account + affiliation proof | User creates SM Apply with institutional identity |
| G-ANT-RAP | Anthropic External Researcher Access | POTENTIALLY_ELIGIBLE | READY | no | Console org id + Google account | User creates Console, then pastes drafts |
| G-ANT-OSS | Claude for Open Source | INELIGIBLE | prior draft only | no | GitHub account age | Do not file |
| G-CUR-LEGACY | Cursor legacy student discount | INELIGIBLE | n/a | no | Closed 2026-06-25 | none |
| G-CUR-CREDITS | Cursor academic credits | INSUFFICIENT_EVIDENCE | draft | no | Degree level + Typeform | User confirms master’s/PhD/researcher |
| G-CUR-CAMPUS | Cursor Campus Leads | INSUFFICIENT_EVIDENCE | none | no | Invite-oriented interest form | Optional, not research |
| G-GEM-ACAD | Gemini Academic Program | INSUFFICIENT_EVIDENCE | proposal can be reused | no | PhD/faculty bar + apply URL missing from fetched docs | Re-open the docs page before filing |
| G-GEM-FREE | Gemini API Free Tier | AVAILABLE | n/a | n/a | none for free-tier research pilots | Use without calling it a grant |
| G-MIS-AMB | Mistral Ambassador | POOR_FIT | not prepared as a grant | no | Advocacy record + ambassador agreement | Do not file for credits alone |
| G-HF-GPU | Hugging Face Community GPU Grant | NOT_READY | n/a | no | No Space | After a demo Space |
| G-OAI-COLLECTIVE | OpenAI Student Collective | WRONG_INSTRUMENT | none | no | Campus Lead role; named Korea window through 2026-08-31 | Do not file as API research |
| G-GH-EDU | GitHub Education | POTENTIALLY_ELIGIBLE | none | no | Student documents | User verifies enrollment |

## Duplicate guard

| Check | Result |
| --- | --- |
| Claude for Open Source form | Not opened authenticated. Not sent |
| Codex for OSS form | Read logged-out. Fields extracted. Not sent |
| OpenAI RAP SurveyMonkey | Landing page read. Portal account not created |
| Anthropic RAP Google Form | Questions extracted. Responses not sent |
| Cursor Typeform | URLs recorded. Not filled |
| Mistral Tally | Questions extracted. Not sent |
| Hugging Face Space discussion | No Space, so no discussion |

## Codex for OSS — packet

Official form fields on 2026-12-07 (Marketo form 1464):

| Field | Value |
| --- | --- |
| FirstName | Junhee |
| LastName | Choi |
| Email | *the address on the ChatGPT account that would receive the award. Not filled here* |
| mkto_github_profile | https://github.com/fixitneo |
| mkto_github_repo_url | https://github.com/fixitneo/orca-governance-lab |
| LeadRole | Primary maintainer |

The checkbox values are **Primary maintainer** and **Core maintainer**. Primary is the true description of this repository: sole author with write access. Do not also tick a role on `streetwriters/notesnook`.

There is **no** essay box. OpenAI’s pages say they look at repository usage, ecosystem importance, and active maintenance. This repository is public, MIT, tested, and new. Submitting is not a false statement of primary maintainership. It is also not evidence of wide use. The user should know that a two-day-old repo can be declined without that being a terms violation.

CAPTCHA: `cf-turnstile-response` is required. This session cannot complete it.

Terms: submitting agrees to the Codex for Open Source Program Terms.

## OpenAI RAP — packet

Portal: SurveyMonkey Apply via the official form URL. Review cadence: March, June, September, December. Award lag: 4–6 weeks after that quarter’s review. Credits: up to $1,000, 12 months, no extension.

Paste: [RESEARCH_PROPOSAL.md](RESEARCH_PROPOSAL.md), [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md), [API_CREDIT_BUDGET.md](API_CREDIT_BUDGET.md). Short API-purpose paragraph in [COMPANY_CONTACT_DRAFTS.md](COMPANY_CONTACT_DRAFTS.md).

Do not apply to ChatGPT for Academic Researchers as a substitute: that comparison table limits applicants to research faculty and postdocs.

## Anthropic RAP — packet

Word limits from the live Google Form:

- Team / expertise: **< 200 words**
- Research and why credits matter: **< 300 words**
- Extra credits: default **no**
- QoS: **standard** is the honest choice for timed protocol runs; **low** is acceptable for opportunistic retries. Draft picks standard and explains why.
- Recommended by an Anthropic employee: **no**
- Organization ID: *from console.anthropic.com/settings/organization after the user creates it*

Review: first Monday of each month. Silence means not approved. Reapplication is allowed if substantial time has passed; do not spam.

## What “submitted” would look like

A row flips to submitted only with: UTC timestamp, confirmation page or email subject, and the exact repository or org id sent. None of those exist today.
