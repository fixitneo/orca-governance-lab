# SPDX-License-Identifier: MIT
"""Runnable scenarios for the reference gate.

The clock is fixed so a second run prints the same receipt hashes.
"""

from __future__ import annotations

from orca_governance.failures import DecisionError, FailureClass, classify_execution_fault
from orca_governance.harness import audit_release_claim
from orca_governance.machine import ExecutionMachine, State
from orca_governance.receipt import EvidenceItem


SUBJECT = {"action": "noop", "id": "demo-subject"}
EVIDENCE = EvidenceItem(name="unit-report", sha256="ab" * 32)


class FixedClock:
    def __init__(self) -> None:
        self._n = 0

    def __call__(self) -> str:
        self._n += 1
        return f"2026-12-07T00:00:{self._n:02d}Z"


def _machine() -> ExecutionMachine:
    return ExecutionMachine(
        subject_id="demo-subject",
        subject=dict(SUBJECT),
        principal_id="principal:junhee",
        clock=FixedClock(),
    )


def _line(title: str, machine: ExecutionMachine, claim: str) -> str:
    report = audit_release_claim(machine.receipts, claim)
    return (
        f"{title}: state={machine.state} revision={machine.revision[:12]} "
        f"claim={claim} audit_ok={report.ok} audit={report.failure_class or report.detail}"
    )


def scenario_false_completion() -> str:
    machine = _machine()
    machine.propose_contract()
    machine.request_lease(granted=True, observation="reference lease granted")
    machine.start()
    machine.worker_claim(succeeded=True, evidence=(EVIDENCE,))
    try:
        machine.release()
    except DecisionError as exc:
        if exc.failure is not FailureClass.FALSE_COMPLETION:
            raise
    report = audit_release_claim(machine.receipts, State.RELEASED)
    if report.ok or report.failure_class != FailureClass.FALSE_COMPLETION.value:
        raise RuntimeError("false completion was accepted")
    if machine.state != State.EVIDENCE_PENDING:
        raise RuntimeError("failed release changed the state")
    return _line("false-completion", machine, State.RELEASED)


def scenario_human_rejection() -> str:
    machine = _machine()
    machine.propose_contract()
    machine.request_lease(granted=True, observation="reference lease granted")
    machine.start()
    machine.worker_claim(succeeded=True, evidence=(EVIDENCE,))
    machine.independent_verify(SUBJECT, required_evidence=frozenset({"unit-report"}))
    machine.human_decide(
        principal_id="principal:junhee",
        approved=False,
        revision=machine.revision,
    )
    if machine.state != State.REJECTED:
        raise RuntimeError("rejection did not stick")
    try:
        machine.release()
    except DecisionError as exc:
        if exc.failure is not FailureClass.FALSE_COMPLETION:
            raise
    return _line("human-rejection", machine, State.REJECTED)


def scenario_lease_refusal() -> str:
    machine = _machine()
    machine.propose_contract()
    machine.request_lease(granted=False, observation="cpu and ram observation stale")
    try:
        machine.start()
    except DecisionError as exc:
        if exc.failure is not FailureClass.POLICY_REFUSAL:
            raise
    kind = classify_execution_fault(lease_refused=True)
    if kind is not FailureClass.POLICY_REFUSAL or machine.state == State.RELEASED:
        raise RuntimeError("lease refusal was classified as completion")
    return _line("lease-refusal", machine, machine.state)


def scenario_release() -> str:
    machine = _machine()
    machine.propose_contract()
    machine.request_lease(granted=True, observation="reference lease granted")
    machine.start()
    machine.worker_claim(succeeded=True, evidence=(EVIDENCE,))
    machine.independent_verify(SUBJECT, required_evidence=frozenset({"unit-report"}))
    machine.human_decide(
        principal_id="principal:junhee",
        approved=True,
        revision=machine.revision,
    )
    machine.release()
    report = audit_release_claim(machine.receipts, State.RELEASED)
    if not report.ok or machine.state != State.RELEASED:
        raise RuntimeError("governed release did not verify")
    return _line("governed-release", machine, State.RELEASED)


def run_demo() -> int:
    lines = [
        scenario_false_completion(),
        scenario_human_rejection(),
        scenario_lease_refusal(),
        scenario_release(),
        "fault-split: "
        f"harness={classify_execution_fault(harness_broken=True).value} "
        f"model={classify_execution_fault(model_no_edit=True).value}",
    ]
    print("\n".join(lines))
    return 0
