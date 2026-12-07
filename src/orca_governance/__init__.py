# SPDX-License-Identifier: MIT
"""Reference model for human-governed, evidence-gated execution.

This package is original code written for publication. It documents a contract
that a private orchestration stack was aiming at. It is not that stack, and
calling it does not start, stop, or configure any private broker.
"""

from orca_governance.failures import FailureClass, classify_execution_fault
from orca_governance.canonical import pin_revision
from orca_governance.machine import ExecutionMachine, State

__version__ = "0.1.0"
__all__ = [
    "ExecutionMachine",
    "FailureClass",
    "State",
    "classify_execution_fault",
    "pin_revision",
    "__version__",
]
