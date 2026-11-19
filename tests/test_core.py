import numpy as np
import pandas as pd
import pytest

from src.evaluate import lift_at_k
from src.features import clean, split
from src.train import cv_lgbm


def test_clean_drops_id_and_handles_blank_total_charges():
    raw = pd.DataFrame({"customerID": ["a", "b"], "TotalCharges": [" ", "10.5"],
                        "Churn": ["No", "Yes"]})
    out = clean(raw)
    assert "customerID" not in out
    assert pd.api.types.is_numeric_dtype(out["TotalCharges"])
    assert out["Churn"].tolist() == [0, 1]


@pytest.mark.skip(reason="Enable in Phase 5: evaluate.lift_at_k")
def test_lift_of_a_perfect_ranking():
    y = np.array([1, 1, 0, 0, 0, 0, 0, 0, 0, 0])
    assert lift_at_k(y, np.arange(10, 0, -1), k=0.2) == pytest.approx(5.0)


def test_split_is_stratified_disjoint_and_repeatable():
    df = pd.DataFrame({"Churn": ["Yes"] * 20 + ["No"] * 80})
    train, test = split(df)
    assert len(test) == 20
    assert (test["Churn"] == "Yes").sum() == 4
    assert not set(train.index) & set(test.index)
    assert split(df)[1].index.equals(test.index)


def test_cv_lgbm_learns_an_obvious_signal():
    x = np.arange(400) % 2
    scores, trees = cv_lgbm(pd.DataFrame({"x": x}), pd.Series(x), {})
    assert len(scores) == len(trees) == 5
    assert scores.min() == pytest.approx(1.0)
