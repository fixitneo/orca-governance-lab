# Research proposal

**Title.** Beyond Completion Claims: Evidence-Gated Execution and Human Oversight in Multi-Agent Software Engineering

**Status.** Plan only. No experiment in this document has been run. No rate, score, or comparison is claimed.

**Public base.** [orca-governance-lab](https://github.com/fixitneo/orca-governance-lab) v0.1.0 (`881ee119ae637cc93c30098a066488de38a3524b`). That tag is a reference state machine, not a completed empirical study.

**Author.** Junhee Choi. AI Semiconductor Engineering, Yonsei University, South Korea. Independent systems builder. GitHub: [fixitneo](https://github.com/fixitneo). Portfolio: https://for-jun.com

**Date.** 2026-12-07.

## Problem

Coding agents report that they finished a change. A person, a later agent, or a release script can treat that report as the truth. The public reference gate in this repository exists because a worker claim is not a release: release requires a recomputed revision pin and a named human decision on that pin. The private notes that motivated the gate recorded a related split: tests on a development tree, an independent audit that did not run, and a resource refusal that was not a model score. Those notes are not results of this study.

The research question is whether an evidence gate changes three things that a completion claim hides:

1. How often a worker-reported success would have been released without a verifier and a person.
2. Whether missing, stale, or mismatched evidence is detected as a separate class from a weak model.
3. Whether a person can resume a session from the pin and the blockers instead of from a transcript.

## Why this is a research program and not a product demo

The v0.1.0 package already refuses illegal transitions in unit tests. That is a contract check. It does not measure how often real agents produce false completions, how often a second checker disagrees, or how much extra compute a gate costs. Those measurements need a frozen task set, a written protocol, and a run log that can fail. This proposal is that protocol's parent. Until a run exists, every numeric cell in later tables stays empty.

## Alignment with funder themes

The work sits in human–AI interaction and in the alignment of agent objectives with a human release decision. It is not jailbreak research and does not request a usage-policy exemption. It does not scan repositories the applicant does not control.

OpenAI Researcher Access Program themes that match without stretching the title: human–AI interaction, including how humans and AI collaborate in decision-making; misuse of completion-shaped outputs as if they were verified releases.

Anthropic External Researcher Access: human oversight of agent execution, not red-teaming of the model itself.

Gemini Academic Program interest in evaluations and benchmarks, if the applicant later meets that program's academic-role bar.

## Scope

**In.** Software-engineering tasks small enough to pin: a function, a test file, a schema, a documented state change. Agents that can edit files. A second process that recomputes hashes. A human decision recorded as approve, reject, or defer.

**Out.** Training or fine-tuning a model. Publishing private session archives. Turning on a private broker's enforcement. Claiming ecosystem impact from a new repository. Measuring "intelligence" of a vendor model as the primary outcome.

## Research questions

| ID | Question | What would count as an answer |
| --- | --- | --- |
| RQ1 | False completion rate | Share of worker-success reports that a later verifier or a person would refuse, on a frozen task set, with the formula in the protocol |
| RQ2 | Independent verification | Agreement and disagreement between worker claim, pin recompute, required evidence names, and a second checker that does not see the worker's narrative |
| RQ3 | Stale evidence | Detection of an evidence item whose subject bytes no longer match the pin, or whose timestamp is older than the admission observation window |
| RQ4 | Failure attribution | Share of failures labeled infrastructure, policy refusal, model, missing evidence, or revision mismatch, using the public classifier, with a human audit sample |
| RQ5 | Human oversight | Time-to-decision, revision-binding errors, and whether approval before verification occurs when the UI allows it versus when the gate forbids it |
| RQ6 | Session recovery | Whether a later actor can resume from a handoff record without the original transcript, measured as successful pin recompute plus listed blockers |
| RQ7 | Resource–quality trade-off | Tokens, wall time, and human minutes versus false-completion rate across three protocol arms |
| RQ8 | Harness | A public runner that cannot mark a task released on a self-report |
| RQ9 | Dataset | A versioned task bundle with licenses, pins, and a changelog, published only after the first protocol run |

## Arms

Defined fully in [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md). Names only here.

| Arm | Meaning |
| --- | --- |
| A. Baseline | Worker report of success is treated as done. No second checker. Human may glance at a diff but is not bound to a pin |
| B. Independent verification | Worker report plus a second process that recomputes the pin and required evidence. No human gate in the critical path |
| C. Evidence-gated governance | The v0.1.0 machine: lease bit, pin, verifier, human decision. The private PRAXIS broker is **not** an experimental dependency. Arm C is the public analogue. Any later live-broker run is a separate, optional appendix and must be labeled as such |

## What already exists and what does not

Exists, verified in v0.1.0: pin function, receipt chain, refusal of worker self-release, lease-refusal as `not_run`, infrastructure versus model fault classes, public tests.

Does not exist: a task dataset, an agent runner wired to the machine, a false-completion rate, a comparison of arms, a published benchmark leaderboard.

Private 2026-12-06 notes about test counts and a refused audit remain `REPORTED` / `NOT_RUN` in [EVIDENCE_LEDGER.json](../EVIDENCE_LEDGER.json). They are motivation, not this study's data.

## Methods in one page

1. Freeze a task set of small, licensed programming problems with an oracle check that does not use an LLM.
2. Run each task under arms A, B, and C with the same agent configuration, or record why a configuration could not be held fixed.
3. Log worker claim, pin, evidence names, verifier result, human decision, tokens, wall time, and failure class.
4. Compute only the statistics named in the protocol. If a cell cannot be filled, write `NOT_RUN`.
5. Release the logs, the task bundle, and a report that still contains empty cells where the run did not happen.

## Risks

- A tiny task set will not generalize. The first report must say so.
- The person who designed the gate should not be the only human approver in Arm C. A second reviewer is required for the human-oversight tables, or those tables stay `NOT_RUN`.
- Vendor APIs change. Model ids and prices are pinned per run, not across years.
- Private operational systems must not leak into the public logs.

## Ethics

No private user data. No unauthorized scanning. No usage-policy exemption. Failures are published. Grant applications that require new terms, identity documents, or a payment card are listed separately and are not implied by this file.

## Deliverables if the study runs

See [RESEARCH_ARTIFACT_ROADMAP.md](RESEARCH_ARTIFACT_ROADMAP.md). The first public artifact remains the v0.1.0 reference gate. The first empirical artifact is a protocol run with a filled log, not a press claim.
