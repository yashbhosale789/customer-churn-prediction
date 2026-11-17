"""Cleaning and features for Telco churn."""

import pandas as pd
from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Drop customerID, make TotalCharges numeric (blanks included), map Churn Yes/No to 1/0."""
    out = df.drop(columns="customerID")
    # Blanks are customers not billed yet (tenure 0); any other non-number raises.
    out["TotalCharges"] = pd.to_numeric(out["TotalCharges"].str.strip().replace("", "0"))
    out["Churn"] = out["Churn"].map({"No": 0, "Yes": 1}).astype(int)
    return out


def split(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Stratified 80/20 train/test split. Every phase must use this one."""
    return train_test_split(df, test_size=0.2, stratify=df["Churn"], random_state=42)


def preprocessor() -> ColumnTransformer:
    """Scale numbers, one-hot the rest. Put inside a Pipeline so each CV fold fits its own."""
    numbers = make_column_selector(dtype_include="number")
    return ColumnTransformer(
        [("num", StandardScaler(), numbers)],
        remainder=OneHotEncoder(handle_unknown="ignore"),
    )
