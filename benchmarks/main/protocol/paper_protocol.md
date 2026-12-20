# RiboBEAD main benchmark protocol

## Dataset

- Train60: 54 training and 6 validation RNA structures.
- Split seed: 42.
- Training seeds: 1, 42 and 1234.
- Test scenarios: Test18, Apo_test and Conformational_test.
- Input feature dimension: 136.

## Main continuation training

- Shared upstream initialization: V43, seed 1, epoch 30.
- Load the corresponding seed-specific epoch-10 checkpoint.
- Run an additional 40 epochs using a newly initialized AdamW optimizer.
- Learning rate: 6e-6.
- Batch size: 1.
- Weight decay: 1e-4.
- Gradient clipping: 3.0.
- Hidden dimension: 128.
- Relation conditions: 8.
- Relation embedding dimension: 32.
- Dropout: 0.10.
- Consistency objective weight: 0.08.
- Maximum evidence logit adjustment: 0.06.
- The boundary-structural core remains frozen.

## Main operating points

- Test18: 0.60.
- Apo_test: 0.23.
- Conformational_test: 0.48.

These are inherited scenario-specific thresholds.
The validation-MCC-selected threshold comparison is reported
separately and should not be conflated with this protocol.

## Reproducibility scope

The reported continuation runs share a pretrained initialization.
They are not independent end-to-end training runs.
The independence of the present validation subset from all earlier
prior training could not be established from the available records.
The benchmark also informed historical model development.

See the manuscript and Supplementary Methods M1-M6 for the complete
experimental protocols.
