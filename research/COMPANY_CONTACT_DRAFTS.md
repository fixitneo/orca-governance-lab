# Company contact drafts

**Status.** Unsent. Not an application history.

Do not paste a draft into a form that requires new terms, CAPTCHA, OAuth, a payment card, or identity documents until the user completes that step.

Identity used in drafts: Junhee Choi. Yonsei University, AI Semiconductor Engineering, South Korea. Independent systems builder. https://github.com/fixitneo · https://for-jun.com · public repo https://github.com/fixitneo/orca-governance-lab

Email is left as `{{CHATGPT_OR_CONSOLE_EMAIL}}` so a personal mailbox is not published in this tree.

---

## 1. OpenAI Codex for Open Source

Form: https://openai.com/form/codex-for-oss/

The live form has no comment box. Values:

```
First name: Junhee
Last name: Choi
Email: {{CHATGPT_OR_CONSOLE_EMAIL}}
GitHub profile: https://github.com/fixitneo
GitHub repository URL: https://github.com/fixitneo/orca-governance-lab
Describe your role: Primary maintainer
```

If OpenAI later asks for a written explanation (email or a second form), send this and nothing stronger:

I am the primary maintainer of fixitneo/orca-governance-lab, a public MIT reference implementation of evidence-gated execution for coding agents. A worker cannot mark work released. Release requires a recomputed revision pin and a human decision on that pin. The repository has tests and CI. It is new and is not a widely used library. I am not claiming dependents, download totals, or community size I do not have. I am applying because the published program asks core maintainers of public projects to apply, including projects that do not neatly fit usage thresholds, and because Codex would be used on this public tree for review, tests, and maintainer workflows, not on repositories I do not control.

Do not list `streetwriters/notesnook` as the program repository. Pull request 10655 is an open upstream patch, not maintainership.

---

## 2. OpenAI Researcher Access Program

Landing: https://openai.com/form/researcher-access-program/

Portal: SurveyMonkey Apply (account required). Attach the public proposal. Short answers:

**Research question.** How often do coding-agent completion claims survive independent pin verification and a human release gate, and can infrastructure failures be kept distinct from model failures?

**Program theme.** Human–AI interaction and decision-making; responsible deployment of agents that currently offer a success string in place of a verified release.

**Affiliation.** Yonsei University, AI Semiconductor Engineering, South Korea. Independent student builder with limited institutional compute budget.

**API use.** Public OpenAI models as the worker in a three-arm protocol (baseline completion claim; independent verification; evidence-gated human release). Logs record tokens, pins, and failure class. No fine-tuning. No jailbreak. No scan of third-party private code. Credits requested: up to $1,000 for about 99 logged attempts plus a second model-family replication, as in research/API_CREDIT_BUDGET.md. Unused credit is not a reason to invent extra tasks.

**Publication.** Methods, n, and empty `NOT_RUN` cells will be published in the public repository. Private operational systems will not.

**Countries.** South Korea is on OpenAI’s API supported-country list as of 2026-12-07.

---

## 3. Anthropic External Researcher Access

Form: https://forms.gle/pZYC8f6qYqSKvRWn9

Urgent-only mailbox (not for first filing): researcheraccess@anthropic.com

### Recommended by an Anthropic employee?

No.

### Referrer name

Leave blank.

### Organization ID

`{{ANTHROPIC_CONSOLE_ORG_ID}}` — create at https://console.anthropic.com before sending.

### Individual or team (< 200 words)

Word count of the paragraph below: 162.

I am Junhee Choi, a student in AI Semiconductor Engineering at Yonsei University in South Korea, working independently. I build and govern multi-agent software work: a public MIT reference gate (orca-governance-lab) pins a subject, records a receipt chain, and refuses to treat a worker’s success report as a release. Release requires an independent pin check and a named human decision. I also maintain small public application trees (an AGPL reader repository and a GPL Notesnook fork with one unmerged upstream layout patch). I do not have a funded lab, a large dependent ecosystem, or Anthropic staff as collaborators. The expertise I can show is systems work: execution contracts, failure classification that separates policy refusal and infrastructure faults from model faults, and a refusal to mark an audit that did not run as a pass. I am requesting standard API access to Claude models only as workers inside a published evaluation protocol, not as a product backend and not for jailbreak research.

### Research description (< 300 words)

Word count of the paragraph below: 241.

The project is “Beyond Completion Claims: Evidence-Gated Execution and Human Oversight in Multi-Agent Software Engineering.” Coding agents emit completion claims. People and later agents treat those claims as done work. I want to measure false completion rate: the share of worker-success reports that fail a recomputed revision pin, lack required evidence, or are rejected by a human bound to that pin. I will compare three arms on a frozen, licensed task set: (A) baseline, where a success string is treated as done; (B) independent verification without a human gate; (C) the public evidence gate, with a lease bit, pin, verifier, and human approval. The private operational broker that motivated the design is not an experimental dependency. I will not run the study and then back-fill numbers. Empty cells stay not-run.

Free API credits matter because I am an independent student on one workstation. Local models can run a harness dry-run; they cannot give a logged, comparable worker across arms at the same model id. One thousand dollars is the amount I am requesting, not more. Credits would pay for Claude as the worker on public tasks only, with traces stored as trial JSON in the public repo. I will not use the credits on Claude.ai, will not ask for a usage-policy exemption, and will not scan repositories I do not control. Quality of service: standard, because the protocol needs timed, logged attempts rather than opportunistic retries as the primary data.

### More than $1000?

No.

### Quality of service

My use case will require a standard quality of service.

### Additional information

This filing is not an application to Claude for Open Source. That program remains unsent because GitHub account fixitneo is younger than two years. The two programs are separate.

---

## 4. Cursor academic credits (master’s / PhD / researcher / educator only)

Announcement: https://forum.cursor.com/t/new-campus-community-launches/164026

Typeform URLs on that page (order of appearance, labels not printed next to the href):

- https://anysphere.typeform.com/to/bgTJGDeA
- https://anysphere.typeform.com/to/nTOZdIsC
- https://anysphere.typeform.com/to/x8Mr87nN
- https://anysphere.typeform.com/to/Xq2p21jK

Open the form whose copy says credits for master’s, PhD, researchers, or educators. Do not use the Campus Leads or event-host forms as a credit grant.

Draft if the user is in that population:

I am Junhee Choi, Yonsei University, AI Semiconductor Engineering. I am requesting credits to review and implement the public evaluation harness in https://github.com/fixitneo/orca-governance-lab (evidence-gated execution for coding agents). This is not a request to reopen the legacy student discount, which Cursor closed to new sign-ups on 2026-06-25.

If the user is an undergraduate, do not send this. Use campus events instead.

---

## 5. Gemini Academic Program

Docs: https://ai.google.dev/gemini-api/docs/gemini-for-research

No apply-form URL was present on the page fetched 2026-12-07. Do not guess a Google Form. If the live page later shows a form, reuse the OpenAI RAP research question and state faculty/staff/PhD status only if true.

Free-tier Gemini API use does not require this program.

---

## 6. Mistral Ambassador — do not send as a grant

Form: https://tally.so/r/GxjKqo

The form asks for prior Mistral advocacy, event organizing, and agreement to an ambassador contract. No such public advocacy was verified. A credit-seeking “no, but I would like credits” answer is a poor fit. Leave unsent.

---

## 7. Hugging Face Community GPU Grant — not yet

Apply from an existing Space’s hardware settings. Create a Space only after the local harness dry-run exists. Then the discussion title can be: `Apply for a GPU community grant: Academic project` with a pointer to this repository’s protocol.

---

## 8. GitHub Education

Start from GitHub Education benefits settings. Required: enrollment proof (student ID with date, schedule, transcript, or letter). This session will not upload those files.

---

## 9. OpenAI Student Collective — not a research filing

https://openai.com/student-collective/

Campus Lead role, undergraduate, videos, 4–6 hours/week, Korea window listed through 2026-08-31. Wrong instrument for the study. Not drafted for send.

---

## 10. Unsent note if a program later asks for email and no form exists

Subject: Evidence-gated execution research — resource inquiry (not a duplicate application)

I am not asking to bypass Claude for Open Source account-age rules. I am writing because [program] lists no working apply URL / mailbox on the page I read on 2026-12-07. Public materials: https://github.com/fixitneo/orca-governance-lab and research/RESEARCH_PROPOSAL.md. I will not send this to a guessed address.
