"""Churn dashboard. Run: streamlit run app.py (after python -m src.export)."""

import os
from pathlib import Path

import pandas as pd
import streamlit as st

DATA = Path(os.environ.get("PREDICTIONS_CSV", Path(__file__).parent / "data" / "predictions.csv"))

st.set_page_config(page_title="Customer churn risk", layout="wide")
st.title("Customer churn risk")

if not DATA.exists():
    st.error("No predictions found. Run `python -m src.export` first.")
    st.stop()
df = pd.read_csv(DATA)

with st.sidebar:
    st.header("Filters")
    for column in ["Contract", "InternetService"]:
        options = sorted(df[column].unique())
        df = df[df[column].isin(st.multiselect(column, options, default=options))]
if df.empty:
    st.warning("No customers match these filters.")
    st.stop()

contact = df[df["contact"] == "Yes"].sort_values("churn_probability", ascending=False)
a, b, c = st.columns(3)
a.metric("Customers", f"{len(df):,}")
b.metric("Actual churn rate", f"{df['Churn'].mean():.1%}")
c.metric("To contact", f"{len(contact):,}")

charts = [
    ("Actual churn rate by risk band", "risk_band", "Churn", ["Low", "Medium", "High"]),
    ("Average predicted risk by contract", "Contract", "churn_probability", ["Month-to-month", "One year", "Two year"]),
    ("Average predicted risk by tenure (months)", "tenure_band", "churn_probability", ["0-6", "7-12", "13-24", "25-48", "49-72"]),
]
for column, (title, group, value, order) in zip(st.columns(3), charts):
    table = df.groupby(group)[value].mean().reindex(order).dropna().rename("rate").reset_index()
    column.subheader(title)
    column.bar_chart(table, x=group, y="rate", x_label="", y_label="", sort=False)

st.subheader("Customers to contact, highest risk first")
st.caption("Contact means predicted probability of 0.35 or more, a threshold based on placeholder costs.")
st.dataframe(
    contact[["customerID", "churn_probability", "Contract", "tenure", "MonthlyCharges"]],
    hide_index=True,
)
