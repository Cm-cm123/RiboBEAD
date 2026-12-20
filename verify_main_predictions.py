from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    confusion_matrix,
    f1_score,
    matthews_corrcoef,
    roc_auc_score,
    average_precision_score,
)


ROOT = Path(__file__).resolve().parent

SEEDS = [1, 42, 1234]

DATASETS = {
    "Test18": ("test18", 0.60),
    "Apo": ("apo", 0.23),
    "Conformational": ("conformational", 0.48),
}

METRICS = [
    "Accuracy",
    "Precision",
    "Recall",
    "Specificity",
    "F1",
    "MCC",
    "AUROC",
    "AUPRC",
]


def evaluate(y, prob, threshold):

    pred = (prob >= threshold).astype(int)

    tn, fp, fn, tp = confusion_matrix(
        y, pred, labels=[0, 1]
    ).ravel()

    return {
        "Accuracy": accuracy_score(y, pred),
        "Precision": precision_score(
            y, pred, zero_division=0
        ),
        "Recall": recall_score(
            y, pred, zero_division=0
        ),
        "Specificity": (
            tn / (tn + fp) if tn + fp else np.nan
        ),
        "F1": f1_score(
            y, pred, zero_division=0
        ),
        "MCC": matthews_corrcoef(y, pred),
        "AUROC": roc_auc_score(y, prob),
        "AUPRC": average_precision_score(y, prob),
    }


def main():

    records = []

    print("=" * 72)
    print("RiboBEAD Main Benchmark Result Verification")
    print("=" * 72)

    for seed in SEEDS:

        for dataset, (prefix, threshold) in DATASETS.items():

            path = (
                ROOT
                / "results"
                / "per_residue"
                / f"seed_{seed}"
                / f"{prefix}_per_residue_predictions.tsv"
            )

            if not path.is_file():
                raise FileNotFoundError(path)

            df = pd.read_csv(path, sep="\t")

            if not {"label", "probability"}.issubset(df.columns):
                raise ValueError(
                    f"Missing columns: {path}"
                )

            y = df["label"].to_numpy()
            prob = df["probability"].to_numpy()

            if not np.isin(y, [0, 1]).all():
                raise ValueError(
                    f"Invalid labels: {path}"
                )

            if not np.isfinite(prob).all():
                raise ValueError(
                    f"Non-finite probability: {path}"
                )

            if ((prob < 0) | (prob > 1)).any():
                raise ValueError(
                    f"Probability out of range: {path}"
                )

            metrics = evaluate(y, prob, threshold)

            records.append({
                "Seed": seed,
                "Dataset": dataset,
                **metrics,
            })

            print(
                f"Seed={seed:<4} "
                f"Dataset={dataset:<15} "
                f"N={len(df):<5} "
                f"MCC={metrics['MCC']:.6f} "
                f"AUROC={metrics['AUROC']:.6f} "
                f"AUPRC={metrics['AUPRC']:.6f}"
            )

    results = pd.DataFrame(records)

    assert len(results) == 9

    print("\nDataset-level mean and sample SD:")

    dataset_summary = (
        results.groupby("Dataset")[METRICS]
        .agg(["mean", "std"])
    )

    print(
        dataset_summary.to_string(
            float_format="%.6f"
        )
    )

    macro_by_seed = (
        results.groupby("Seed")[METRICS].mean()
    )

    macro_mean = macro_by_seed.mean()
    macro_std = macro_by_seed.std(ddof=1)

    reference_path = (
        ROOT
        / "results"
        / "main_benchmark"
        / "ribodib_epoch40_3seed_macro_summary.tsv"
    )

    reference = pd.read_csv(
        reference_path, sep="\t"
    ).iloc[0]

    comparison = pd.DataFrame(index=METRICS)

    comparison["Reported_mean"] = [
        reference[f"{m}_mean"]
        for m in METRICS
    ]

    comparison["Reported_SD"] = [
        reference[f"{m}_std"]
        for m in METRICS
    ]

    comparison["Recomputed_mean"] = macro_mean
    comparison["Recomputed_SD"] = macro_std

    comparison["Difference"] = (
        comparison["Recomputed_mean"]
        - comparison["Reported_mean"]
    )

    print("\nMacro-level comparison:")

    print(
        comparison.to_string(
            float_format="%.6f"
        )
    )

    print(
        "\nNumerical differences between archived "
        "predictions and reported summaries are "
        "shown explicitly."
    )

    print(
        "This evaluation does not constitute independent "
        "end-to-end model training reproduction."
    )


if __name__ == "__main__":
    main()

