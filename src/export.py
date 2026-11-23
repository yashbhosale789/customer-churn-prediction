"""Write one row per customer, with risk and segments, for the Power BI dashboard."""

from pathlib import Path

import numpy as np
import pandas as pd

from src.features import clean, split
from src.train import DATA, PARAMS, fit_lgbm, folds

OUTPUT = Path(__file__).parent.parent / "data" / "predictions.csv"
THRESHOLD = 0.35  # docs/DECISIONS.md


def main() -> None:
    """Entry point for `python -m ...`."""
    raw = pd.read_csv(DATA)
    train, test = split(clean(raw))
    X, y = train.drop(columns="Churn"), train["Churn"]

    # Every customer is scored by a model that did not learn from them.
    risk = pd.Series(np.nan, index=raw.index)
    for fit_idx, score_idx in folds().split(X, y):
        model = fit_lgbm(X.iloc[fit_idx], y.iloc[fit_idx], PARAMS)
        risk.loc[X.index[score_idx]] = model.predict_proba(X.iloc[score_idx])[:, 1]
    final = fit_lgbm(X, y, PARAMS)
    risk.loc[test.index] = final.predict_proba(test.drop(columns="Churn"))[:, 1]
    assert risk.notna().all()

    out = clean(raw).assign(
        customerID=raw["customerID"],
        data_set=np.where(raw.index.isin(test.index), "test", "train"),
        churn_probability=risk.round(4),
        risk_band=pd.cut(risk, [0, 0.15, THRESHOLD, 1], right=False, labels=["Low", "Medium", "High"]),
        contact=np.where(risk >= THRESHOLD, "Yes", "No"),
        tenure_band=pd.cut(raw["tenure"], [-1, 6, 12, 24, 48, 72], labels=["0-6", "7-12", "13-24", "25-48", "49-72"]),
    )
    out.to_csv(OUTPUT, index=False)
    print(f"Wrote {len(out)} rows to {OUTPUT}")
    print(out.groupby("risk_band", observed=True)["Churn"].agg(customers="size", churn_rate="mean").round(3))
    print(f"Contact: {(out['contact'] == 'Yes').sum()}")


if __name__ == "__main__":
    main()
