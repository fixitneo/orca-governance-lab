# Examples

`evidence_gate_demo.py` runs four scenarios and exits 0 only if each one matches the contract:

1. A successful worker claim cannot release.
2. A human rejection cannot release.
3. A refused lease does not start work and is not a model failure.
4. Pin, independent verification, and human approval can release, and the harness accepts that claim.

```bash
python examples/evidence_gate_demo.py
```

The clock inside the demo is fixed. Receipt hashes are stable across runs. The subject revision is the digest in `benchmarks/vectors.json`.
