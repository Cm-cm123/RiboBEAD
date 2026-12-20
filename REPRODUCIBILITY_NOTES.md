# Reproducibility Scope

This repository provides a partial research release.

## Main Benchmark

The reported benchmark summaries and archived residue-level
predictions are preserved as separate experimental records.

Archived predictions can be evaluated using:

    python verify_main_predictions.py

Small numerical differences exist between metrics recomputed
from the archived predictions and the reported benchmark
summaries.

These records should not be treated as identical until their
provenance has been fully reconciled.

## HARIBOSS Benchmark

Recorded validation and test predictions can be evaluated using:

    python benchmarks/hariboss_compatible/01_code/verify_hariboss.py

## Current Release Limitations

Result verification is distinct from independent end-to-end
model training reproduction.

The current public release does not include the complete
model implementation, training scripts, or model checkpoints.

Additional materials for confidential peer-review evaluation
may be coordinated through the journal's editorial process.

## Historical Source Paths

Paths beginning with `original_project/` refer to historical
experimental source records. They do not imply that all
referenced files are included in this release.

Only the original absolute workspace path prefix was
normalized. Experimental metric values were preserved.
