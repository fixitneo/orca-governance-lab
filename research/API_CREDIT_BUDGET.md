# API credit budget

**Status.** Estimate for planning. No grant has been awarded. No paid API run for this study has been executed. Prices change; pin a vendor price page to a date before spending.

**Date of this estimate.** 2026-12-07.

## What the estimate is for

The first empirical run in [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md): 30 tasks × 3 arms × 1 model family, plus a 10% retry allowance, plus a small verifier that is not an LLM.

The v0.1.0 reference gate itself uses no API.

## Units

A "call" here is one agent attempt that may include several tool round-trips. The table uses **rough token envelopes**, not measured traces.

Assumed envelope per agent attempt, until a real log replaces it:

| Piece | Tokens in | Tokens out |
| --- | --- | --- |
| Task brief and files | 8,000 | — |
| Tool traces and edits | 12,000 | 4,000 |
| Worker summary | 1,000 | 500 |
| **Envelope** | **21,000** | **4,500** |

Trials: \(30 \times 3 = 90\) attempts, plus 9 retries = **99 attempts**.

Total envelope: about **2.1M input tokens** and **0.45M output tokens**.

Verifier and oracle are local. Human review is time, not API credit.

## Credit targets by program

Amounts below are **caps published by the program**, not awards.

| Source | Published cap | Fit for this envelope | Notes |
| --- | --- | --- | --- |
| OpenAI Researcher Access Program | Up to $1,000 API credits, 12 months | Enough for several pinned runs at current public API prices, if awarded | SurveyMonkey Apply. Affiliation check. Not ChatGPT seats |
| Anthropic External Researcher Access | $1,000 API credits to a Console org, monthly review | Same | Credits do not apply to Claude.ai. Need a Console org id |
| OpenAI Codex for Open Source | API credits amount **not published**; plus 6 months ChatGPT Pro if selected | Pro seat would cover interactive coding, not the logged API study, unless the award letter says otherwise | Discretionary. Form has no credit-amount field |
| Gemini Academic Program | Credit amount **not published** | Unknown | PhD / faculty / staff language on the docs page |
| Gemini API free tier | Rate-limited, no grant | Pilot only | Not a substitute for a pinned paid run |
| Hugging Face Community GPU Grant | Hardware time for a Space, not API dollars | Irrelevant until a public Space exists | No Space in this repository |
| Mistral Ambassador | Credits amount **not published** | Not budgeted | Role is advocacy, not a research grant |
| Cursor academic credits | Amount **not published** | Interactive IDE use, not the API log | Degree-level form |

If no grant arrives, the study still has a local path: the public gate, local models, and a smaller task set. That path is slower. It is not a hidden paid run.

## Allocation if $1,000 API credits arrive

This split is a plan, not a purchase.

| Bucket | Share | Purpose |
| --- | --- | --- |
| Arm comparison, one model family | 50% | 99-attempt envelope |
| Second model family replication | 25% | Same bundle, new model id, separate table |
| Held for retries and price spikes | 15% | |
| Unused at month 11 | 10% | Do not rush a sloppy run to avoid expiry |

OpenAI Researcher Access credits expire in 12 months and cannot be extended, per the 2026-12-07 FAQ. Anthropic credits sit on a Console org. Mixing the two in one FCR table is forbidden.

## What is not in the budget

- Private PRAXIS GPU leases.
- Paid Cursor or ChatGPT subscriptions bought to "look like" a grant.
- Fine-tuning.
- Scanning other people's private repositories.

## Invoice rule

A later results paper that mentions dollars must attach the billing period and the model ids. An estimate in this file is not that invoice.
