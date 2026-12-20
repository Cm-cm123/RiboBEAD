# RiboBEAD

**RiboBEAD: Boundary-Selective Communication and Evidential
Decision Refinement for Residue-Level RNA–Small-Molecule
Binding-Site Prediction**

## Overview

RiboBEAD is a computational framework for residue-level
RNA–small-molecule binding-site prediction.

The framework integrates boundary-selective communication
and evidential decision refinement for RNA binding-site
prediction.

## Current Release

This repository provides a partial research release
associated with a manuscript submitted to the Journal of
Chemical Information and Modeling (JCIM).

The release includes:

- Benchmark protocols and dataset information.
- Dataset manifests and split records.
- Benchmark and ablation results.
- Recorded residue-level predictions.
- Evaluation and result-verification scripts.

The complete model implementation, training scripts,
and model checkpoints are not included in the current
public release.

Additional materials required for confidential peer-review
evaluation may be coordinated through the journal's
editorial process, subject to applicable sharing policies.

## Repository Structure

| Path | Description |
| --- | --- |
| benchmarks/ | Benchmark protocols and evaluation scripts |
| data/ | Dataset manifests and split records |
| results/ | Experimental results and recorded predictions |
| verify_main_predictions.py | Main benchmark result evaluation |
| requirements-evaluation.txt | Evaluation dependencies |
| REPRODUCIBILITY_NOTES.md | Reproducibility scope and limitations |

## Installation

Install the evaluation dependencies:

    python -m pip install -r requirements-evaluation.txt

## Main Benchmark Result Verification

From the repository root, run:

    python verify_main_predictions.py

## HARIBOSS Result Verification

From the repository root, run:

    python benchmarks/hariboss_compatible/01_code/verify_hariboss.py

## Reproducibility Scope

The evaluation scripts recompute metrics from recorded
predictions. This is distinct from independent end-to-end
model training reproduction.

See REPRODUCIBILITY_NOTES.md for further details.

## Data Sources

Please refer to benchmarks/data_sources.md and the
corresponding benchmark protocols.

## Citation

Bibliographic information will be updated when available.
