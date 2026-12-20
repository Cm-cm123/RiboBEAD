# Benchmark Documentation and Data Sources

## Main Benchmark

The main benchmark follows the RNA–small-molecule
binding-site benchmark resources associated with MVRBind.

The evaluation includes the Train60 dataset and three
test scenarios:

- Test18 (ligand-bound structures)
- Apo_test (ligand-free structures)
- Conformational_test (conformationally varied structures)

The Train60 dataset is divided into 54 training and
6 validation RNA structures.

The following materials are included in this repository:

- [Dataset protocol and statistics](../results/supplementary/S1_dataset_protocol.tsv)
- [Training and validation split](../data/splits/mvrbind_train60_split_seed42.tsv)
- [Main benchmark protocol](main/protocol/paper_protocol.md)
- [Recorded residue-level predictions](../results/per_residue/)
- [Main benchmark results](../results/main_benchmark/)

Original benchmark resource:
https://github.com/cschen-y/MVRBind

## HARIBOSS-Compatible Benchmark

The external evaluation uses 353 compatible RNA structures
from HARIBOSS benchmark resources.

The harmonized evaluation contains four benchmark Sets
and three model seeds.

The following materials are included:

- [Structure manifest](../data/hariboss/mvrbind_compatible_353_manifest.tsv)
- [Evaluation protocol](hariboss_compatible/protocol/HARIBOSS_FINAL_EVALUATOR_AUTHORITY.txt)
- [Recorded validation and test predictions](../results/hariboss/run_level/ribobead/)
- [Benchmark results and statistical analyses](../results/hariboss/)

Original database resource:
https://hariboss.pasteur.cloud/

## Supplementary Experimental Records

Additional experimental settings, benchmark comparisons,
ablation results, and statistical analyses are indexed in:

[Supplementary table index](../results/supplementary/SUPPLEMENTARY_TABLE_INDEX.tsv)

Dataset citations and further methodological details are
provided in the manuscript and Supporting Information.

## Availability Scope

This release contains benchmark documentation, selected
dataset manifests, split records, experimental results,
archived predictions, and metric-verification scripts.

It does not distribute the complete original third-party
datasets, the full RiboBEAD model implementation, or
model checkpoints.

The available records support result verification rather
than independent end-to-end model training.

See [Reproducibility Notes](../REPRODUCIBILITY_NOTES.md)
for details and limitations.
