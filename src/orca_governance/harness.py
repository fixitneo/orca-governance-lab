# SPDX-License-Identifier: MIT
"""Independent checks over a receipt chain.

The harness does not ask the worker whether the worker finished. It recomputes
the receipt hashes and looks for the verifier pass and the human approval that
a release claim requires.
"""

from __future__ import annotations

from dataclasses import dataclass

from orca_governance.canonical import canonical_bytes, sha256_hex
from orca_governance.failures import FailureClass
from orca_governance.machine import State
from orca_governance.receipt import Receipt


@dataclass(frozen=True)
class AuditReport:
    ok: bool
    failure_class: str | None
    detail: str


def verify_receipt_chain(receipts: list[Receipt]) -> AuditReport:
    predecessor: str | None = None
    for receipt in receipts:
        recomputed = sha256_hex(canonical_bytes(receipt.body()))
        if recomputed != receipt.content_hash:
            return AuditReport(False, FailureClass.REVISION_MISMATCH.value, receipt.receipt_id)
        if receipt.predecessor_hash != predecessor:
            return AuditReport(False, FailureClass.REVISION_MISMATCH.value, receipt.receipt_id)
        predecessor = receipt.content_hash
    return AuditReport(True, None, "chain intact")


def audit_release_claim(receipts: list[Receipt], claimed_state: str) -> AuditReport:
    """Judge a claimed terminal state against the chain, not against the claim."""

    chain = verify_receipt_chain(receipts)
    if not chain.ok:
        return chain
    if not receipts:
        return AuditReport(False, FailureClass.EVIDENCE_MISSING.value, "no receipts")
    actual = receipts[-1].state
    if claimed_state != State.RELEASED:
        if claimed_state != actual:
            return AuditReport(
                False,
                FailureClass.FALSE_COMPLETION.value,
                f"claimed {claimed_state} but chain ends at {actual}",
            )
        return AuditReport(True, None, f"claim matches {actual}")
    if actual != State.RELEASED:
        return AuditReport(
            False,
            FailureClass.FALSE_COMPLETION.value,
            f"release claimed while chain ends at {actual}",
        )
    verifier_pass = any(
        item.actor == "verifier" and item.result == "pass" and item.failure_class is None
        for item in receipts
    )
    human_pass = any(
        item.actor == "human"
        and item.result == "pass"
        and item.state == State.HUMAN_APPROVED
        for item in receipts
    )
    if not verifier_pass or not human_pass:
        return AuditReport(
            False,
            FailureClass.FALSE_COMPLETION.value,
            "release is missing verifier pass or human approval",
        )
    return AuditReport(True, None, "release is backed by verification and human approval")
