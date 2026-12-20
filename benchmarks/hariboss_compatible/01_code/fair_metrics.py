import numpy as np
from sklearn.metrics import (
    roc_auc_score,
    average_precision_score,
    matthews_corrcoef,
    precision_score,
    recall_score,
    f1_score,
    accuracy_score,
)

def safe_auc(y, p):
    y = np.asarray(y).astype(int).reshape(-1)
    p = np.asarray(p).astype(float).reshape(-1)
    if len(np.unique(y)) < 2:
        return np.nan
    return float(roc_auc_score(y, p))

def safe_auprc(y, p):
    y = np.asarray(y).astype(int).reshape(-1)
    p = np.asarray(p).astype(float).reshape(-1)
    if len(np.unique(y)) < 2:
        return np.nan
    return float(average_precision_score(y, p))

def metrics_at_threshold(y, p, thr):
    y = np.asarray(y).astype(int).reshape(-1)
    p = np.asarray(p).astype(float).reshape(-1)
    pred = (p >= float(thr)).astype(int)

    return {
        "mcc": float(matthews_corrcoef(y, pred)),
        "precision": float(precision_score(y, pred, zero_division=0)),
        "recall": float(recall_score(y, pred, zero_division=0)),
        "f1": float(f1_score(y, pred, zero_division=0)),
        "accuracy": float(accuracy_score(y, pred)),
    }

def choose_threshold_on_val(y_val, p_val):
    p_val = np.asarray(p_val).astype(float).reshape(-1)
    candidates = np.unique(np.quantile(p_val, np.linspace(0.01, 0.99, 99)))

    best_thr = 0.5
    best_mcc = -999.0

    for thr in candidates:
        m = metrics_at_threshold(y_val, p_val, thr)["mcc"]
        if m > best_mcc:
            best_mcc = m
            best_thr = float(thr)

    return best_thr, best_mcc

def evaluate_with_val_threshold(y_val, p_val, y_test, p_test):
    thr, val_mcc = choose_threshold_on_val(y_val, p_val)

    out = {
        "val_selected_threshold": float(thr),
        "val_mcc_at_selected_threshold": float(val_mcc),
        "test_auc": safe_auc(y_test, p_test),
        "test_auprc": safe_auprc(y_test, p_test),
    }

    m05 = metrics_at_threshold(y_test, p_test, 0.5)
    for k, v in m05.items():
        out[f"test_{k}_at_0p5"] = v

    mv = metrics_at_threshold(y_test, p_test, thr)
    for k, v in mv.items():
        out[f"test_{k}_at_valthr"] = v

    return out
