#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Run the reference gate scenarios without installing the package.

From the repository root:

    python examples/evidence_gate_demo.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from orca_governance.demo import run_demo  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(run_demo())
