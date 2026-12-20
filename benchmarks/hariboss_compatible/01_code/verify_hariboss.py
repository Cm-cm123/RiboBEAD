"""Verify the released HARIBOSS residue-level predictions."""

from pathlib import Path
import numpy as np
import pandas as pd

from fair_metrics import evaluate_with_val_threshold

ROOT = Path(__file__).resolve().parents[3]

RESULTS = ROOT / "results" / "hariboss"

REFERENCE = (
    RESULTS / "hariboss_paper5_harmonized_12cell.tsv"
)

METRICS = {
    "AUROC": "test_auc",
    "AUPRC": "test_auprc",
    "MCC": "test_mcc_at_valthr",
    "Precision": "test_precision_at_valthr",
    "Recall": "test_recall_at_valthr",
    "F1": "test_f1_at_valthr",
    "Accuracy": "test_accuracy_at_valthr",
}


def main():

    reference = pd.read_csv(
        REFERENCE, sep="\t"
    )

    reference = reference[
        reference["method"] == "RiboDIB-compatible"
    ]

    assert len(reference) == 12

    records = []

    for set_id in range(1, 5):

        for seed in (1, 42, 1234):

            run = (
                RESULTS / "run_level" / "ribobead"
                / f"set{set_id}" / f"seed_{seed}"
            )

            val = pd.read_csv(
                run / "validation_predictions.tsv",
                sep="\t"
            )

            test = pd.read_csv(
                run / "test_predictions.tsv",
                sep="\t"
            )

            result = evaluate_with_val_threshold(
                val["y_true"],
                val["y_score"],
                test["y_true"],
                test["y_score"]
            )

            expected = reference[
                (reference["set"] == set_id)
                & (reference["seed"] == seed)
            ]

            assert len(expected) == 1

            expected = expected.iloc[0]

            row = {
                "set": set_id,
                "seed": seed,
            }

            for name, key in METRICS.items():

                value = float(result[key])

                np.testing.assert_allclose(
                    value,
                    float(expected[name]),
                    rtol=0,
                    atol=1e-8
                )

                row[name] = value

            records.append(row)

            print(
                f"[PASS] Set {set_id}, seed {seed}"
            )

    df = pd.DataFrame(records)

    summary = pd.DataFrame({
        "Mean": df[list(METRICS)].mean(),
        "SD": df[list(METRICS)].std(ddof=1)
    })

    print("\nHARIBOSS verification results:")
    print(summary.to_string(float_format="%.6f"))

    print("\nHARIBOSS prediction verification: PASS")


if __name__ == "__main__":
    main()
