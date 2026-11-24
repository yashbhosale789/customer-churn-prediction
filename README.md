# customer-churn-prediction

> **Result (held-out test set, 1,409 customers):** the top 20% by risk captures 51% of churners (2.54x lift).

Status: complete. Plan: [docs/PLAN.md](docs/PLAN.md). Docs: [docs/README.md](docs/README.md).

## Business framing

A telecom loses revenue when customers leave. Retention offers cost money, so this project ranks customers by churn risk to decide whom to contact first, and picks a contact threshold from assumed costs. It predicts who churns, not who an offer would persuade to stay.

## Metric and success criteria

Primary metric: PR-AUC. Headline business metric: lift in the top 20% by risk. Accuracy is not used, because predicting "no churn" for everyone already scores well on it.

The final model beats logistic regression on CV PR-AUC and reaches at least 2.0x lift in the top 20%. If it doesn't, this README will say so.

## Results

| Model or method | Main metric | Lift in top 20% (CV) |
|---|---|---|
| Majority class (baseline) | CV PR-AUC 0.265 | 1.00 (no ranking) |
| Logistic regression | CV PR-AUC 0.662 | 2.54 |
| CART tree | CV PR-AUC 0.618 | 2.44 |
| Final (LightGBM) | CV PR-AUC 0.668 | 2.54 |

Test set, run once:

| Model | PR-AUC | ROC-AUC | Brier | Lift in top 20% | Churners captured in top 20% |
|---|---|---|---|---|---|
| Logistic regression | 0.634 | 0.842 | 0.138 | 2.48 | 50% |
| LightGBM (final) | 0.654 | 0.847 | 0.135 | 2.54 | 51% |

![PR, gain, lift and calibration curves](reports/figures/evaluation.png)

## How to reproduce

Get the data first ([data/README.md](data/README.md)), then:

```
pip install -r requirements.txt
python -m src.train
python -m src.evaluate
python -m src.export
```

## Approach

- **Data:** IBM Telco Customer Churn sample, 7,043 customers, 26.5% churn in the training set.
- **Features:** the original columns without `customerID`. Numbers are scaled and categories one-hot encoded.
- **Validation:** 20% stratified test set held out from the start, used once for the final scores. Model choices use stratified 5-fold CV on the other 80%.
- **Models:** majority class, logistic regression, CART tree and LightGBM with early stopping. Class weights and SMOTE were tried and did not improve PR-AUC.

## Contact threshold

**Contact customers whose predicted churn probability is 0.35 or higher.**

Assumptions (placeholders, not real figures): an offer costs 50, keeping a customer is worth 500, and the offer retains 30% of would-be churners.

On out-of-fold training predictions:

| Threshold | Customers contacted | Churners reached | Expected profit per 1,000 customers |
|---|---|---|---|
| 0.35 (chosen) | 32% | 71% | 12,141 |
| 0.50 | 20% | 51% | 10,117 |

The threshold moves a lot with the assumptions: from 0.18 when the offer costs 25 to 0.76 when it costs 100. Replace the placeholders with real figures before using it.

## What drives the predictions

![SHAP summary](reports/figures/shap_summary.png)

Contract type, tenure and monthly charges move predictions the most. This shows what the model relies on, not what causes churn.

Three training customers:

- **Highest risk (95%, churned):** in their first month, on a month-to-month contract, paying 93.55 a month for fiber internet with no online security or tech support. Everything points the same way. [Plot](reports/figures/shap_customer_high.png)
- **At the threshold (35%, stayed):** the month-to-month contract and fiber internet raise the risk, while 32 months as a customer and paying by mailed check lower it. [Plot](reports/figures/shap_customer_threshold.png)
- **Lowest risk (under 1%, stayed):** a two-year contract, 71 months as a customer and a bill of 19.80 a month. [Plot](reports/figures/shap_customer_low.png)

## Dashboard

![Streamlit dashboard](reports/figures/dashboard.png)

After `python -m src.export`, run `streamlit run app.py`. It runs locally, because the data is not in the repository.

## Key findings and limitations

- Both success criteria are met: LightGBM beats logistic regression on CV PR-AUC, and its top 20% lift is above 2.0.
- The margin over logistic regression is small (0.668 against 0.662 in CV), with the same top 20% lift in CV (2.54). Logistic regression would be a reasonable simpler choice.

Leakage check ([docs/VALIDATION.md](docs/VALIDATION.md)):

- `customerID` is dropped before modelling.
- Scaling, encoding and SMOTE are fitted on training folds only. The one fill (blank `TotalCharges` to 0) is a constant.
- No column name suggests something recorded after the churn decision, but the data has no timestamps, so this cannot be verified.

## Next steps

- Replace the placeholder costs with real ones and recompute the threshold.
- Run a controlled test of the retention offer, to learn whom it actually persuades.
- Check the model on data from a later period.
