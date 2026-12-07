# SPDX-License-Identifier: MIT
"""Evidence-gated execution state machine.

This is a reference model published with this repository. It is not the
private PRAXIS broker, and it does not reserve CPU, RAM, or a GPU.

A worker claim can move work to evidence pending. It cannot release it.
Release requires an independent verifier pass and a human decision bound to
the same revision pin.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

from orca_governance.canonical import pin_revision
from orca_governance.failures import DecisionError, FailureClass
from orca_governance.receipt import EvidenceItem, Receipt, issue_receipt


class State:
    PROPOSED = "proposed"
    CONTRACTED = "contracted"
    RUNNING = "running"
    EVIDENCE_PENDING = "evidence_pending"
    INDEPENDENTLY_VERIFIED = "independently_verified"
    HUMAN_APPROVED = "human_approved"
    RELEASED = "released"
    REJECTED = "rejected"
    FAILED = "failed"
    ROLLED_BACK = "rolled_back"


TERMINAL = frozenset({State.RELEASED, State.REJECTED, State.FAILED, State.ROLLED_BACK})


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


@dataclass
class ExecutionMachine:
    subject_id: str
    subject: dict[str, Any]
    principal_id: str
    clock: Callable[[], str] = _utc_now
    revision: str = ""
    state: str = State.PROPOSED
    lease: str | None = None
    verified: bool = False
    receipts: list[Receipt] = field(default_factory=list)
    _seq: int = 0

    def __post_init__(self) -> None:
        self.subject = dict(self.subject)
        self.revision = pin_revision(self.subject)

    def propose_contract(self) -> Receipt:
        self._require_state(State.PROPOSED)
        self.state = State.CONTRACTED
        return self._emit(
            actor="human",
            result="pass",
            failure_class=None,
            note="revision pinned; release still requires verification and human approval",
        )

    def request_lease(self, *, granted: bool, observation: str) -> Receipt:
        """Record a lease decision.

        `granted` is an input from a resource policy. This model does not
        measure a machine. A refusal stays on the contracted revision and is
        not_run rather than a model failure.
        """

        self._require_state(State.CONTRACTED)
        if self.lease is not None:
            raise self._refuse(FailureClass.CONTRACT_VIOLATION, "lease already decided")
        if granted:
            self.lease = "granted"
            return self._emit(
                actor="broker",
                result="pass",
                failure_class=None,
                note=observation,
            )
        self.lease = "refused"
        return self._emit(
            actor="broker",
            result="refuse",
            failure_class=FailureClass.POLICY_REFUSAL.value,
            note=observation,
        )

    def start(self) -> Receipt:
        self._require_state(State.CONTRACTED)
        if self.lease != "granted":
            self._emit(
                actor="broker",
                result="not_run",
                failure_class=FailureClass.POLICY_REFUSAL.value,
                note="start refused because no lease is granted",
            )
            raise DecisionError(
                FailureClass.POLICY_REFUSAL,
                "start refused because no lease is granted",
            )
        self.state = State.RUNNING
        return self._emit(actor="worker", result="pass", failure_class=None, note="admitted")

    def worker_claim(
        self,
        *,
        succeeded: bool,
        evidence: tuple[EvidenceItem, ...] = (),
        fault: FailureClass | None = None,
    ) -> Receipt:
        """Accept a worker report. This never releases the subject."""

        self._require_state(State.RUNNING)
        if succeeded:
            self.state = State.EVIDENCE_PENDING
            return self._emit(
                actor="worker",
                result="pass",
                failure_class=None,
                evidence=evidence,
                note="worker claim only; not a release",
            )
        failure = fault or FailureClass.MODEL
        if failure in {FailureClass.FALSE_COMPLETION, FailureClass.HUMAN_REJECTION}:
            raise self._refuse(FailureClass.CONTRACT_VIOLATION, "worker cannot assign that class")
        self.state = State.FAILED
        return self._emit(
            actor="worker",
            result="fail",
            failure_class=failure.value,
            evidence=evidence,
            note="worker reported failure",
        )

    def independent_verify(
        self,
        subject: Mapping[str, Any],
        *,
        required_evidence: frozenset[str],
    ) -> Receipt:
        self._require_state(State.EVIDENCE_PENDING)
        recomputed = pin_revision(dict(subject))
        if recomputed != self.revision:
            self.state = State.FAILED
            return self._emit(
                actor="verifier",
                result="fail",
                failure_class=FailureClass.REVISION_MISMATCH.value,
                note="verifier recomputed a different revision",
            )
        presented = {item.name for receipt in self.receipts for item in receipt.evidence}
        missing = sorted(required_evidence - presented)
        if missing:
            self.state = State.FAILED
            return self._emit(
                actor="verifier",
                result="fail",
                failure_class=FailureClass.EVIDENCE_MISSING.value,
                note="missing evidence: " + ",".join(missing),
            )
        self.verified = True
        self.state = State.INDEPENDENTLY_VERIFIED
        return self._emit(
            actor="verifier",
            result="pass",
            failure_class=None,
            note="independent verification passed for the pinned revision",
        )

    def human_decide(self, *, principal_id: str, approved: bool, revision: str) -> Receipt:
        if principal_id != self.principal_id:
            raise self._refuse(FailureClass.CONTRACT_VIOLATION, "principal does not match")
        if revision != self.revision:
            raise self._refuse(
                FailureClass.REVISION_MISMATCH,
                "human decision is not bound to the pinned revision",
            )
        if self.state in TERMINAL or self.state == State.ROLLED_BACK:
            raise self._refuse(FailureClass.CONTRACT_VIOLATION, "subject is already closed")
        if not approved:
            self.state = State.REJECTED
            return self._emit(
                actor="human",
                result="refuse",
                failure_class=FailureClass.HUMAN_REJECTION.value,
                note="human principal rejected",
            )
        if self.state != State.INDEPENDENTLY_VERIFIED or not self.verified:
            raise self._refuse(
                FailureClass.CONTRACT_VIOLATION,
                "human approval cannot replace independent verification",
            )
        self.state = State.HUMAN_APPROVED
        return self._emit(
            actor="human",
            result="pass",
            failure_class=None,
            note="human principal approved the verified revision",
        )

    def release(self) -> Receipt:
        if self.state != State.HUMAN_APPROVED or not self.verified:
            self._emit(
                actor="harness",
                result="refuse",
                failure_class=FailureClass.FALSE_COMPLETION.value,
                note=f"release refused from state {self.state}",
            )
            raise DecisionError(
                FailureClass.FALSE_COMPLETION,
                f"release refused from state {self.state}",
            )
        self.state = State.RELEASED
        return self._emit(
            actor="human",
            result="pass",
            failure_class=None,
            note="released under human approval of the verified revision",
        )

    def rollback(self, *, principal_id: str) -> Receipt:
        if principal_id != self.principal_id:
            raise self._refuse(FailureClass.CONTRACT_VIOLATION, "principal does not match")
        if self.state not in {State.FAILED, State.REJECTED, State.RELEASED}:
            raise self._refuse(
                FailureClass.CONTRACT_VIOLATION,
                "rollback is only defined after failure, rejection, or release",
            )
        self.state = State.ROLLED_BACK
        self.verified = False
        return self._emit(
            actor="human",
            result="pass",
            failure_class=None,
            note="human principal rolled the subject back",
        )

    def _require_state(self, expected: str) -> None:
        if self.state != expected:
            raise self._refuse(
                FailureClass.CONTRACT_VIOLATION,
                f"expected state {expected}, found {self.state}",
            )

    def _refuse(self, failure: FailureClass, message: str) -> DecisionError:
        return DecisionError(failure, message)

    def _emit(
        self,
        *,
        actor: str,
        result: str,
        failure_class: str | None,
        note: str,
        evidence: tuple[EvidenceItem, ...] = (),
    ) -> Receipt:
        self._seq += 1
        predecessor = self.receipts[-1].content_hash if self.receipts else None
        receipt = issue_receipt(
            receipt_id=f"rct-{self._seq:04d}",
            subject_id=self.subject_id,
            revision=self.revision,
            state=self.state,
            actor=actor,
            result=result,
            failure_class=failure_class,
            evidence=evidence,
            predecessor_hash=predecessor,
            created_at=self.clock(),
            note=note,
        )
        self.receipts.append(receipt)
        return receipt
