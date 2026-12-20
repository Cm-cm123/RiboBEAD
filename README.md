# RiboBEAD

**Boundary-Selective Communication and Evidential Decision
Refinement for Residue-Level RNA–Small-Molecule Binding-Site
Prediction**

## Overview

RiboBEAD is a computational framework for residue-level
RNA–small-molecule binding-site prediction. It integrates
boundary-selective communication and evidential decision
refinement with a pretrained multi-view structural prior.

The research evaluates RNA binding-site prediction across
ligand-bound, apo, and conformationally varied structures,
together with an external HARIBOSS-compatible benchmark.

## Release Scope

This repository provides a partial research release
associated with the RiboBEAD manuscript.

Available materials include:

- Benchmark protocols and dataset manifests.
- Dataset split records and construction summaries.
- Benchmark comparisons and ablation results.
- Recorded residue-level predictions.
- Mechanism analysis and statistical test results.
- Evaluation and result-verification scripts.

The complete model implementation, training scripts,
and model checkpoints are not included in this release.

Additional materials required for confidential peer-review
evaluation may be coordinated through the journal's
editorial process, subject to applicable sharing policies.

## Benchmarks

### Main benchmark

| Dataset | RNA structures | Residues |
| --- | ---: | ---: |
| Train60 | 60 | 3054 |
| Training subset | 54 | 2852 |
| Validation subset | 6 | 202 |
| Test18 | 18 | 610 |
| Apo | 8 | 546 |
| Conformational | 47 | 1160 |

The three test scenarios contain 73 structures in total.

The main evaluation includes three model seeds:
`1`, `42`, and `1234`.

See the [main benchmark protocol](benchmarks/main/protocol/paper_protocol.md)
for the reported experimental settings and limitations.

### HARIBOSS-compatible benchmark

The external benchmark contains a manifest of 353 compatible
RNA structures.

The harmonized evaluation uses four benchmark Sets and three
model seeds, resulting in 12 Set-by-seed evaluation cells.

See the [HARIBOSS manifest](data/hariboss/mvrbind_compatible_353_manifest.tsv)
and [evaluation protocol](benchmarks/hariboss_compatible/protocol/HARIBOSS_FINAL_EVALUATOR_AUTHORITY.txt).

## Repository Structure

| Path | Description |
| --- | --- |
| `benchmarks/` | Benchmark protocols and evaluation utilities |
| `data/` | Dataset manifests and split records |
| `results/main_benchmark/` | Main benchmark results |
| `results/ablation/` | Ablation study summaries |
| `results/hariboss/` | HARIBOSS results and recorded predictions |
| `results/per_residue/` | Main benchmark residue-level predictions |
| `results/mechanism/` | Mechanism analysis results |
| `results/supplementary/` | Supplementary experimental records |
| `results/figure_data/` | Data associated with result figures |
| `verify_main_predictions.py` | Main benchmark metric verification |
| `requirements-evaluation.txt` | Evaluation dependencies |

A detailed index is available in
[SUPPLEMENTARY_TABLE_INDEX.tsv](results/supplementary/SUPPLEMENTARY_TABLE_INDEX.tsv).

## Installation

The released evaluation scripts can run on a CPU.

Clone the repository after it becomes publicly accessible:

```bash
git clone https://github.com/Cm-cm123/RiboBEAD.git
cd RiboBEAD
```

Use a Python 3.10 environment and install the recorded
evaluation dependencies:

```bash
python -m pip install -r requirements-evaluation.txt
```

No pretrained model checkpoint is required for verification
of the archived predictions.

## Result Verification

### Main benchmark

```bash
python verify_main_predictions.py
```

The script recomputes evaluation metrics from nine
archived prediction files across three test scenarios
and three model seeds.

It also reports numerical differences between the archived
predictions and the manuscript-associated summaries.

Small discrepancies remain between these experimental records.
They should not be interpreted as exactly reproduced manuscript
results.

### HARIBOSS benchmark

```bash
python benchmarks/hariboss_compatible/01_code/verify_hariboss.py
```

This script verifies 12 RiboBEAD evaluation cells against
the harmonized five-method benchmark records.

The harmonized records and the separately archived S13
paired-analysis records should not be treated as interchangeable.

## Historical Naming

Some archived experimental records retain historical
development identifiers, including `RiboDIB` and
`RiboDIB-compatible`.

These identifiers are retained for experimental provenance
within the RiboBEAD project.

Historical filenames and metric values are preserved where
possible to maintain traceability.

## Reproducibility Scope

Metric recomputation from archived predictions is distinct
from independent end-to-end model training or prediction
generation.

For details concerning the data records, evaluation scope,
and limitations, see
[REPRODUCIBILITY_NOTES.md](REPRODUCIBILITY_NOTES.md).

## Benchmark Documentation

Dataset sources, experimental settings, and evaluation
protocols are documented in the manuscript, Supporting
Information, and corresponding benchmark documentation.

See [benchmarks/data_sources.md](benchmarks/data_sources.md)
for additional information.

## Citation

Bibliographic information will be updated when available.
