"""Cleaning and features for Telco churn."""

import pandas as pd


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Drop customerID, make TotalCharges numeric (blanks included), map Churn Yes/No to 1/0."""
    raise NotImplementedError
