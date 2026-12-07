# SPDX-License-Identifier: MIT
"""Behavior tests for the public reference gate."""

from __future__ import annotations

import json
import sys
import unittest
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from orca_governance.canonical import pin_revision  # noqa: E402
from orca_governance.demo import run_demo  # noqa: E402
from orca_governance.failures import DecisionError, FailureClass, classify_execution_fault  # noqa: E402
from orca_governance.harness import audit_release_claim, verify_receipt_chain  # noqa: E402
from orca_governance.machine import ExecutionMachine, State  # noqa: E402
from orca_governance.receipt import EvidenceItem  # noqa: E402

SUBJECT = {"action": "noop", "id": "demo-subject"}
EVIDENCE = EvidenceItem(name="unit-report", sha256="ab" * 32)
GOLDEN = "e9acc8e3d4d633d8bdf10501970444605fb14b3335f5b0ca033021727b8faed7"


class Clock:
    def __init__(self) -> None:
        self.n = 0

    def __call__(self) -> str:
        self.n += 1
        return f"2026-12-07T00:00:{self.n:02d}Z"


def machine() -> ExecutionMachine:
    return ExecutionMachine("demo-subject", dict(SUBJECT), "principal:junhee", clock=Clock())


def governed_release(item: ExecutionMachine | None = None) -> ExecutionMachine:
    item = item or machine()
    item.propose_contract()
    item.request_lease(granted=True, observation="granted for test")
    item.start()
    item.worker_claim(succeeded=True, evidence=(EVIDENCE,))
    item.independent_verify(SUBJECT, required_evidence=frozenset({"unit-report"}))
    item.human_decide(principal_id="principal:junhee", approved=True, revision=item.revision)
    item.release()
    return item


class ReferenceModelTest(unittest.TestCase):
    def test_golden_revision_pin(self) -> None:
        self.assertEqual(pin_revision(SUBJECT), GOLDEN)
        vector = json.loads((ROOT / "benchmarks" / "vectors.json").read_text(encoding="utf-8"))
        self.assertEqual(pin_revision(vector["subject"]), vector["sha256"])
        self.assertEqual(vector["sha256"], GOLDEN)

    def test_worker_claim_is_not_release(self) -> None:
        item = machine()
        item.propose_contract()
        item.request_lease(granted=True, observation="ok")
        item.start()
        item.worker_claim(succeeded=True, evidence=(EVIDENCE,))
        self.assertEqual(item.state, State.EVIDENCE_PENDING)
        with self.assertRaises(DecisionError) as caught:
            item.release()
        self.assertIs(caught.exception.failure, FailureClass.FALSE_COMPLETION)
        self.assertEqual(item.state, State.EVIDENCE_PENDING)
        report = audit_release_claim(item.receipts, State.RELEASED)
        self.assertFalse(report.ok)
        self.assertEqual(report.failure_class, FailureClass.FALSE_COMPLETION.value)

    def test_refused_release_can_still_be_verified(self) -> None:
        item = machine()
        item.propose_contract()
        item.request_lease(granted=True, observation="ok")
        item.start()
        item.worker_claim(succeeded=True, evidence=(EVIDENCE,))
        with self.assertRaises(DecisionError):
            item.release()
        item.independent_verify(SUBJECT, required_evidence=frozenset({"unit-report"}))
        self.assertEqual(item.state, State.INDEPENDENTLY_VERIFIED)

    def test_tampered_subject_fails_verification(self) -> None:
        item = machine()
        item.propose_contract()
        item.request_lease(granted=True, observation="ok")
        item.start()
        item.worker_claim(succeeded=True, evidence=(EVIDENCE,))
        item.independent_verify({"action": "changed", "id": "demo-subject"}, required_evidence=frozenset())
        self.assertEqual(item.state, State.FAILED)
        self.assertEqual(item.receipts[-1].failure_class, FailureClass.REVISION_MISMATCH.value)

    def test_missing_evidence_is_not_a_model_fault(self) -> None:
        item = machine()
        item.propose_contract()
        item.request_lease(granted=True, observation="ok")
        item.start()
        item.worker_claim(succeeded=True)
        item.independent_verify(SUBJECT, required_evidence=frozenset({"unit-report"}))
        self.assertEqual(item.receipts[-1].failure_class, FailureClass.EVIDENCE_MISSING.value)

    def test_human_approval_is_bound_to_revision_and_principal(self) -> None:
        item = machine()
        item.propose_contract()
        item.request_lease(granted=True, observation="ok")
        item.start()
        item.worker_claim(succeeded=True, evidence=(EVIDENCE,))
        item.independent_verify(SUBJECT, required_evidence=frozenset({"unit-report"}))
        with self.assertRaises(DecisionError) as wrong_revision:
            item.human_decide(principal_id="principal:junhee", approved=True, revision="0" * 64)
        self.assertIs(wrong_revision.exception.failure, FailureClass.REVISION_MISMATCH)
        with self.assertRaises(DecisionError) as wrong_person:
            item.human_decide(principal_id="other", approved=True, revision=item.revision)
        self.assertIs(wrong_person.exception.failure, FailureClass.CONTRACT_VIOLATION)
        self.assertEqual(item.state, State.INDEPENDENTLY_VERIFIED)

    def test_early_human_approval_cannot_skip_verification(self) -> None:
        item = machine()
        item.propose_contract()
        item.request_lease(granted=True, observation="ok")
        item.start()
        item.worker_claim(succeeded=True, evidence=(EVIDENCE,))
        with self.assertRaises(DecisionError) as caught:
            item.human_decide(principal_id="principal:junhee", approved=True, revision=item.revision)
        self.assertIs(caught.exception.failure, FailureClass.CONTRACT_VIOLATION)
        self.assertEqual(item.state, State.EVIDENCE_PENDING)

    def test_human_rejection_blocks_release(self) -> None:
        item = machine()
        item.propose_contract()
        item.request_lease(granted=True, observation="ok")
        item.start()
        item.worker_claim(succeeded=True, evidence=(EVIDENCE,))
        item.independent_verify(SUBJECT, required_evidence=frozenset({"unit-report"}))
        item.human_decide(principal_id="principal:junhee", approved=False, revision=item.revision)
        self.assertEqual(item.state, State.REJECTED)
        with self.assertRaises(DecisionError) as caught:
            item.release()
        self.assertIs(caught.exception.failure, FailureClass.FALSE_COMPLETION)

    def test_lease_refusal_is_not_run_and_not_a_model_failure(self) -> None:
        item = machine()
        item.propose_contract()
        item.request_lease(granted=False, observation="published available is zero")
        with self.assertRaises(DecisionError) as caught:
            item.start()
        self.assertIs(caught.exception.failure, FailureClass.POLICY_REFUSAL)
        self.assertEqual(item.state, State.CONTRACTED)
        self.assertEqual(item.receipts[-1].result, "not_run")
        self.assertIs(classify_execution_fault(lease_refused=True), FailureClass.POLICY_REFUSAL)

    def test_infrastructure_and_model_faults_stay_distinct(self) -> None:
        self.assertIs(
            classify_execution_fault(harness_broken=True, model_no_edit=True),
            FailureClass.INFRASTRUCTURE,
        )
        self.assertIs(classify_execution_fault(model_no_edit=True), FailureClass.MODEL)
        item = machine()
        item.propose_contract()
        item.request_lease(granted=True, observation="ok")
        item.start()
        item.worker_claim(succeeded=False, fault=FailureClass.INFRASTRUCTURE)
        self.assertEqual(item.receipts[-1].failure_class, FailureClass.INFRASTRUCTURE.value)
        self.assertNotEqual(item.receipts[-1].failure_class, FailureClass.MODEL.value)

    def test_governed_release_and_chain(self) -> None:
        item = governed_release()
        self.assertEqual(item.state, State.RELEASED)
        self.assertTrue(verify_receipt_chain(item.receipts).ok)
        report = audit_release_claim(item.receipts, State.RELEASED)
        self.assertTrue(report.ok)
        schema = json.loads((ROOT / "schemas" / "verification-receipt.schema.json").read_text(encoding="utf-8"))
        body_keys = set(item.receipts[-1].as_dict())
        self.assertTrue(set(schema["required"]).issubset(body_keys))

    def test_tampered_receipt_breaks_the_chain(self) -> None:
        item = governed_release()
        item.receipts[2] = replace(item.receipts[2], note="edited after the fact")
        report = verify_receipt_chain(item.receipts)
        self.assertFalse(report.ok)
        self.assertEqual(report.failure_class, FailureClass.REVISION_MISMATCH.value)

    def test_rollback_requires_the_principal(self) -> None:
        item = machine()
        item.propose_contract()
        item.request_lease(granted=True, observation="ok")
        item.start()
        item.worker_claim(succeeded=False, fault=FailureClass.MODEL)
        with self.assertRaises(DecisionError):
            item.rollback(principal_id="other")
        item.rollback(principal_id="principal:junhee")
        self.assertEqual(item.state, State.ROLLED_BACK)
        self.assertTrue(verify_receipt_chain(item.receipts).ok)

    def test_demo_entrypoint(self) -> None:
        from contextlib import redirect_stdout
        from io import StringIO

        buffer = StringIO()
        with redirect_stdout(buffer):
            self.assertEqual(run_demo(), 0)
        self.assertIn("false_completion", buffer.getvalue())
        self.assertIn("governed-release", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
