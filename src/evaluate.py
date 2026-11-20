"""Metrics, lift and the one-off test set evaluation."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.calibration import CalibrationDisplay
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    PrecisionRecallDisplay,
    average_precision_score,
    brier_score_loss,
    roc_auc_score,
)
from sklearn.pipeline import make_pipeline

from src.features import clean, preprocessor, split
from src.train import DATA, PARAMS, fit_lgbm

FIGURE = Path(__file__).parent.parent / "reports" / "figures" / "evaluation.png"


def lift_at_k(y_true: np.ndarray, y_score: np.ndarray, k: float = 0.2) -> float:
    """Churn rate in the top k share by score, divided by the overall churn rate."""
    y_true = np.asarray(y_true)
    top = np.argsort(-np.asarray(y_score), kind="stable")[: round(len(y_true) * k)]
    return float(y_true[top].mean() / y_true.mean())


def evaluate(train: pd.DataFrame, test: pd.DataFrame, figure: Path) -> pd.DataFrame:
    """Fit on train, score on test, save the plots and return one row of metrics per model."""
    X, y = train.drop(columns="Churn"), train["Churn"]
    X_test, y_test = test.drop(columns="Churn"), test["Churn"].to_numpy()
    models = {
        "Logistic regression": make_pipeline(preprocessor(), LogisticRegression(max_iter=1000)).fit(X, y),
        "LightGBM": fit_lgbm(X, y, PARAMS),
    }

    fig, ((pr, gain), (lift, cal)) = plt.subplots(2, 2, figsize=(11, 9))
    share = np.arange(1, len(y_test) + 1) / len(y_test)
    rows = {}
    for name, model in models.items():
        p = model.predict_proba(X_test)[:, 1]
        ranked = y_test[np.argsort(-p, kind="stable")]
        PrecisionRecallDisplay.from_predictions(y_test, p, name=name, ax=pr)
        CalibrationDisplay.from_predictions(y_test, p, n_bins=10, strategy="uniform", name=name, ax=cal)
        gain.plot(share, ranked.cumsum() / ranked.sum(), label=name)
        lift.plot(share, ranked.cumsum() / np.arange(1, len(ranked) + 1) / ranked.mean(), label=name)
        lift_20 = lift_at_k(y_test, p)
        top = ranked[: round(len(ranked) * 0.2)]
        rows[name] = {
            "PR-AUC": average_precision_score(y_test, p),
            "ROC-AUC": roc_auc_score(y_test, p),
            "Brier": brier_score_loss(y_test, p),
            "lift@20%": lift_20,
            "churners captured@20%": top.sum() / ranked.sum(),
        }
    gain.plot([0, 1], [0, 1], "k--", label="random")
    lift.axhline(1, color="black", linestyle="--", label="random")
    pr.set_title("Precision-recall")
    gain.set(title="Cumulative gain", xlabel="Share of customers contacted", ylabel="Share of churners reached")
    lift.set(title="Lift", xlabel="Share of customers contacted", ylabel="Lift")
    cal.set_title("Calibration")
    gain.legend()
    lift.legend()
    fig.tight_layout()
    fig.savefig(figure, dpi=150)
    plt.close(fig)
    return pd.DataFrame(rows).T


def main() -> None:
    """Entry point for `python -m ...`."""
    train, test = split(clean(pd.read_csv(DATA)))
    print(evaluate(train, test, FIGURE).round(4).to_string())


if __name__ == "__main__":
    main()
