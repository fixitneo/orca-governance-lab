# SPDX-License-Identifier: MIT
"""Verification receipts.

A receipt is a frozen record. Its content hash covers every field except the
hash itself. The next receipt stores that hash as predecessor_hash. Editing a
past receipt breaks the chain.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from orca_governance.canonical import canonical_bytes, sha256_hex

SCHEMA_VERSION = 1
ACTORS = frozenset({"human", "worker", "verifier", "broker", "harness"})
RESULTS = frozenset({"pass", "fail", "refuse", "not_run"})


@dataclass(frozen=True)
class EvidenceItem:
    name: str
    sha256: str

    def as_dict(self) -> dict[str, str]:
        return {"name": self.name, "sha256": self.sha256}


@dataclass(frozen=True)
class Receipt:
    schema_version: int
    receipt_id: str
    subject_id: str
    revision: str
    state: str
    actor: str
    result: str
    failure_class: str | None
    evidence: tuple[EvidenceItem, ...]
    predecessor_hash: str | None
    created_at: str
    note: str
    content_hash: str

    def body(self) -> dict[str, Any]:
        evidence = [item.as_dict() for item in self.evidence]
        return {
            "schema_version": self.schema_version,
            "receipt_id": self.receipt_id,
            "subject_id": self.subject_id,
            "revision": self.revision,
            "state": self.state,
            "actor": self.actor,
            "result": self.result,
            "failure_class": self.failure_class,
            "evidence": evidence,
            "predecessor_hash": self.predecessor_hash,
            "created_at": self.created_at,
            "note": self.note,
        }

    def as_dict(self) -> dict[str, Any]:
        data = self.body()
        data["content_hash"] = self.content_hash
        return data


def issue_receipt(
    *,
    receipt_id: str,
    subject_id: str,
    revision: str,
    state: str,
    actor: str,
    result: str,
    failure_class: str | None,
    evidence: tuple[EvidenceItem, ...] = (),
    predecessor_hash: str | None,
    created_at: str,
    note: str = "",
) -> Receipt:
    if actor not in ACTORS:
        raise ValueError(f"unknown actor: {actor}")
    if result not in RESULTS:
        raise ValueError(f"unknown result: {result}")
    ordered = tuple(sorted(evidence, key=lambda item: item.name))
    draft = Receipt(
        schema_version=SCHEMA_VERSION,
        receipt_id=receipt_id,
        subject_id=subject_id,
        revision=revision,
        state=state,
        actor=actor,
        result=result,
        failure_class=failure_class,
        evidence=ordered,
        predecessor_hash=predecessor_hash,
        created_at=created_at,
        note=note,
        content_hash="",
    )
    digest = sha256_hex(canonical_bytes(draft.body()))
    return Receipt(
        schema_version=draft.schema_version,
        receipt_id=draft.receipt_id,
        subject_id=draft.subject_id,
        revision=draft.revision,
        state=draft.state,
        actor=draft.actor,
        result=draft.result,
        failure_class=draft.failure_class,
        evidence=draft.evidence,
        predecessor_hash=draft.predecessor_hash,
        created_at=draft.created_at,
        note=draft.note,
        content_hash=digest,
    )
