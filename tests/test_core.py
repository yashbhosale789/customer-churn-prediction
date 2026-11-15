import numpy as np
import pandas as pd
import pytest

from src.evaluate import lift_at_k
from src.features import clean


@pytest.mark.skip(reason="Enable in Phase 1: features.clean")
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
