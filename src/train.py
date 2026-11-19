"""Train the models and report CV PR-AUC on the training set."""

from pathlib import Path

import lightgbm as lgb
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline, make_pipeline

from src.features import clean, preprocessor, split

DATA = Path(__file__).parent.parent / "data" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
SEED = 42
# Best of the grid in notebooks/03_modeling.ipynb.
PARAMS = {"num_leaves": 7, "learning_rate": 0.05, "min_child_samples": 100}


def folds() -> StratifiedKFold:
    return StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)


def fit_lgbm(X: pd.DataFrame, y: pd.Series, params: dict) -> Pipeline:
    """Fit LightGBM, early stopping on 15% held out from X so the scoring fold stays unseen."""
    X_fit, X_val, y_fit, y_val = train_test_split(X, y, test_size=0.15, stratify=y, random_state=SEED)
    pre = preprocessor().fit(X_fit)
    model = lgb.LGBMClassifier(
        n_estimators=5000, metric="average_precision", random_state=SEED, verbose=-1, **params
    )
    model.fit(
        pre.transform(X_fit), y_fit,
        eval_X=pre.transform(X_val), eval_y=y_val,
        callbacks=[lgb.early_stopping(100, verbose=False)],
    )
    return Pipeline([("pre", pre), ("model", model)])


def cv_lgbm(X: pd.DataFrame, y: pd.Series, params: dict) -> tuple[np.ndarray, list[int]]:
    """PR-AUC and the number of trees kept, per fold."""
    scores, trees = [], []
    for train_idx, test_idx in folds().split(X, y):
        model = fit_lgbm(X.iloc[train_idx], y.iloc[train_idx], params)
        proba = model.predict_proba(X.iloc[test_idx])[:, 1]
        scores.append(average_precision_score(y.iloc[test_idx], proba))
        trees.append(model["model"].best_iteration_)
    return np.array(scores), trees


def load_train() -> tuple[pd.DataFrame, pd.Series]:
    train = clean(split(pd.read_csv(DATA))[0])
    return train.drop(columns="Churn"), train["Churn"]


def main() -> None:
    """Entry point for `python -m ...`."""
    X, y = load_train()
    logreg = cross_val_score(
        make_pipeline(preprocessor(), LogisticRegression(max_iter=1000)),
        X, y, cv=folds(), scoring="average_precision",
    )
    boosted, trees = cv_lgbm(X, y, PARAMS)
    print(f"Logistic regression CV PR-AUC: {logreg.mean():.4f} +/- {logreg.std():.4f}")
    print(f"LightGBM            CV PR-AUC: {boosted.mean():.4f} +/- {boosted.std():.4f}  trees {trees}")


if __name__ == "__main__":
    main()
