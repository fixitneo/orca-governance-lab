# Benchmarks

`vectors.json` freezes one subject document and the SHA-256 of its canonical JSON. `tests/test_reference_model.py` recomputes the pin and fails if the digest changes.

That is a reproducibility check for the contract. It is not a model-quality score, a download count, or a measurement of the private broker.

Private local-model scores from 2026-12-06 are discussed in [TECHNICAL_CASE_STUDIES.md](../TECHNICAL_CASE_STUDIES.md) and are marked reported. They are not copied into this directory as if they had been reproduced here.
