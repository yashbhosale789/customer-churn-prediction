from pathlib import Path

import pandas as pd
from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).parent.parent / "app.py")


def test_dashboard_counts_and_empty_filter(tmp_path, monkeypatch):
    csv = tmp_path / "predictions.csv"
    pd.DataFrame({
        "customerID": ["a", "b"], "Contract": ["Month-to-month", "Two year"],
        "InternetService": ["DSL", "No"], "Churn": [1, 0], "churn_probability": [0.9, 0.1],
        "risk_band": ["High", "Low"], "contact": ["Yes", "No"], "tenure_band": ["0-6", "49-72"],
        "tenure": [1, 60], "MonthlyCharges": [90.0, 20.0],
    }).to_csv(csv, index=False)
    monkeypatch.setenv("PREDICTIONS_CSV", str(csv))

    at = AppTest.from_file(APP, default_timeout=30).run()
    assert not at.exception
    assert [m.value for m in at.metric] == ["2", "50.0%", "1"]

    at.multiselect[0].set_value([]).run()
    assert not at.exception and at.warning
