# Experiment protocol

**Status.** Spec only. Zero protocol tasks have been executed for this study. Do not copy numbers from private notes into result tables.

**Companion.** [RESEARCH_PROPOSAL.md](RESEARCH_PROPOSAL.md)

## 0. Pre-registration of empty results

Every result table in a later report starts with `n = 0` and status `NOT_RUN`. Filling a cell requires a run id, a task id, an arm id, and a log path in this repository or a tagged release.

## 1. Task set

### Inclusion

- A subject that can be serialized as JSON or as a git tree and pinned with `pin_revision` or a tree hash.
- An oracle that is not an LLM: unit tests, a schema, or a hash of a known-good file.
- License that allows redistribution of the task text (MIT, Apache-2.0, BSD, or CC-BY).
- Small enough that one agent attempt fits in a documented token budget.

### Exclusion

- Tasks whose oracle is "the model said it looks good".
- Private product trees.
- Tasks that require scanning a third-party repository without permission.

### Size for the first run

Target: 30 tasks. If fewer than 10 licensed tasks are actually frozen, the run is a pilot and must not be titled a benchmark.

### Versioning

`datasets/<name>/MANIFEST.json` lists task ids, licenses, oracle commands, and the pin of the bundle. Changing one task changes the bundle pin.

## 2. Arms

Hold the agent, the model id, the decoding settings, and the wall-clock limit fixed across arms, or record the deviation.

### Arm A — Baseline

1. Admit the task with no lease check, or with a lease bit forced true.
2. Let the worker edit.
3. If the worker reports success, mark the trial `claimed_done`.
4. Do **not** run the independent verifier before that mark.
5. After the mark, a hidden oracle still runs for measurement. The baseline agent does not see the oracle. The hidden oracle is not shown to the worker as a release signal.

### Arm B — Independent verification

1. Same worker as Arm A.
2. After a success claim, recompute the pin from disk.
3. Check that every required evidence name is present and that each evidence hash matches the bytes on disk.
4. If the pin or evidence fails, the trial is not `verified`.
5. No human decision is required for this arm.

### Arm C — Evidence-gated governance

1. `request_lease` with a documented lease bit. If false, record `not_run` / `policy_refusal` and stop.
2. Worker claim moves the subject to `evidence_pending` only.
3. Independent verify as in Arm B.
4. A human who is not the worker approves or rejects the **same** revision. Approval before verification is a protocol violation and is recorded as `contract_violation` if it occurs.
5. Release only from `human_approved`.

Arm C uses the public package. It does not start the private PRAXIS broker. If a later appendix uses that broker, the appendix has its own run id and cannot overwrite Arm C.

## 3. Metrics

Formulas use counts from one frozen bundle and one model id. Do not mix model ids in a single rate.

### False completion rate (RQ1)

Let \(S\) be trials where the worker reported success.

Let \(R\) be the subset of \(S\) that Arm C would refuse (verifier fail, missing evidence, revision mismatch, or human reject). For Arm A, \(R\) is computed by a hidden copy of the Arm C checks that the baseline process does not use as a release signal.

\[
\mathrm{FCR} = \frac{|R|}{|S|}
\]

If \(|S| = 0\), FCR is `NOT_RUN`, not 0.

### Independent verification (RQ2)

- Pin match rate: share of success claims whose recomputed pin equals the admitted pin.
- Evidence completeness: share with all required names.
- Verifier–worker disagreement: success claim and verifier fail.

### Stale evidence (RQ3)

An evidence item is stale if its subject pin is not the admitted pin, or if a documented observation timestamp is older than the admission window used in that run. Count detections and misses against a planted-stale subset of at least 5 tasks, or mark RQ3 `NOT_RUN`.

### Failure attribution (RQ4)

Each failed or refused trial gets one class from `classify_execution_fault` / the receipt `failure_class`. A 20-trial human audit, if performed, reports agreement with that class. If the audit is not performed, say so.

### Human oversight (RQ5)

- Binding errors: approve on a digest that is not the admitted pin.
- Early approval: approve before verifier pass.
- Time-to-decision in seconds, from verifier pass to recorded decision.
- Second-reviewer requirement: if only the author reviews, RQ5 tables are `NOT_RUN`.

### Session recovery (RQ6)

After a handoff record is written, a second process with no transcript must recompute the pin and list open blockers. Success is binary per trial.

### Resource–quality trade-off (RQ7)

Per arm: input tokens, output tokens, wall seconds, human minutes, FCR, pin match rate. No dollars in the result table unless the invoice for that run is attached. Budget estimates live in [API_CREDIT_BUDGET.md](API_CREDIT_BUDGET.md) and are not results.

## 4. Logging

Each trial writes one JSON object:

```json
{
  "run_id": "",
  "task_id": "",
  "arm": "A",
  "model_id": "",
  "admitted_pin": "",
  "worker_result": "",
  "verifier_result": "",
  "human_decision": null,
  "failure_class": null,
  "tokens_in": null,
  "tokens_out": null,
  "wall_s": null,
  "status": "NOT_RUN"
}
```

A trial with `status: "NOT_RUN"` is not a pass.

## 5. Analysis that is forbidden

- Treating private 173 / 31 test counts as this study's n.
- Treating a refused audit as a completed Arm C run.
- Averaging across model ids without a table per id.
- Filling FCR with 0 because no worker has been called yet.

## 6. Stop rules

Stop a run if logs would include secrets, private paths, or a third-party repository the applicant cannot publish. Stop an arm if the agent configuration cannot be held fixed, and report the arm as `NOT_RUN` rather than substituting a different model silently.

## 7. First executable check that is not the study

The v0.1.0 unit tests remain the check that the gate refuses self-release. They are not FCR. Command:

```bash
python -m unittest discover -s tests -v
python examples/evidence_gate_demo.py
```
