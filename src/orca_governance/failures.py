# SPDX-License-Identifier: MIT
"""Failure classes.

A refused lease, a broken harness, and a model that did not edit files are
different events. Collapsing them into one "failed" bit is how a system
reports false completion or "fixes" the wrong layer.
"""

from __future__ import annotations

from enum import Enum


class FailureClass(str, Enum):
    POLICY_REFUSAL = "policy_refusal"
    EVIDENCE_MISSING = "evidence_missing"
    REVISION_MISMATCH = "revision_mismatch"
    FALSE_COMPLETION = "false_completion"
    INFRASTRUCTURE = "infrastructure"
    MODEL = "model"
    HUMAN_REJECTION = "human_rejection"
    CONTRACT_VIOLATION = "contract_violation"


class DecisionError(Exception):
    """A transition was refused. State is left unchanged."""

    def __init__(self, failure: FailureClass, message: str) -> None:
        self.failure = failure
        super().__init__(message)


def classify_execution_fault(
    *,
    lease_refused: bool = False,
    harness_broken: bool = False,
    model_no_edit: bool = False,
    revision_mismatch: bool = False,
    missing_evidence: bool = False,
    human_rejected: bool = False,
) -> FailureClass:
    """Pick one class. Earlier causes win, because later symptoms are downstream.

    Order: human stop, policy refusal, infrastructure, revision, missing
    evidence, then model behavior. A harness that cannot import the work
    must not be recorded as the model failing the task.
    """

    if human_rejected:
        return FailureClass.HUMAN_REJECTION
    if lease_refused:
        return FailureClass.POLICY_REFUSAL
    if harness_broken:
        return FailureClass.INFRASTRUCTURE
    if revision_mismatch:
        return FailureClass.REVISION_MISMATCH
    if missing_evidence:
        return FailureClass.EVIDENCE_MISSING
    if model_no_edit:
        return FailureClass.MODEL
    raise ValueError("no fault flag was set")
