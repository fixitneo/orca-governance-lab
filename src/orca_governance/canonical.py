# SPDX-License-Identifier: MIT
"""Canonical JSON and content hashes for revision pins.

The pin is the SHA-256 of canonical UTF-8 JSON. Key order, separators, and
encoding are part of the contract. A later reader must get the same digest
without trusting the caller to remember how the bytes were produced.
"""

from __future__ import annotations

import hashlib
import json
from typing import Any


def canonical_bytes(value: Any) -> bytes:
    """Return deterministic UTF-8 JSON bytes.

    Objects become dicts with sorted keys. There is no insignificant
    whitespace. Non-finite floats are rejected because they are not
    portable JSON.
    """

    try:
        text = json.dumps(
            value,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
    except (TypeError, ValueError) as exc:
        raise ValueError("value is not canonically serializable") from exc
    return text.encode("utf-8")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def pin_revision(subject: Any) -> str:
    """Pin a subject document to an immutable revision id."""

    return sha256_hex(canonical_bytes(subject))
