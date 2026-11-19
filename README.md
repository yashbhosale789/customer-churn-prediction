# customer-churn-prediction

> **Result (placeholder, not measured yet):** Top 20% by risk captures X% of churners (Y x lift).

Status: LightGBM trained, evaluation next. Plan: [docs/PLAN.md](docs/PLAN.md). Docs: [docs/README.md](docs/README.md).

## Business framing

A telecom loses revenue when customers leave. Retention offers cost money, so this project ranks customers by churn risk to decide whom to contact first, and picks a contact threshold from assumed costs. It predicts who churns, not who an offer would persuade to stay.

## Metric and success criteria

Primary metric: PR-AUC. Headline business metric: lift in the top 20% by risk. Accuracy is not used, because predicting "no churn" for everyone already scores well on it.

The final model beats logistic regression on CV PR-AUC and reaches at least 2.0x lift in the top 20%. If it doesn't, this README will say so.

## Results

| Model or method | Main metric | Lift over baseline |
|---|---|---|
| Majority class (baseline) | CV PR-AUC 0.265 | - |
| Logistic regression | CV PR-AUC 0.662 | TBD |
| CART tree | CV PR-AUC 0.618 | TBD |
| Final (LightGBM) | CV PR-AUC 0.668 | TBD |

Figures go here from `reports/figures/`.

## How to reproduce

Get the data first ([data/README.md](data/README.md)), then:

```
pip install -r requirements.txt
python -m src.train
python -m src.evaluate
```

## Approach

Data, features, validation, models. TBD.

## Key findings and limitations

TBD. Include the leakage check from [docs/VALIDATION.md](docs/VALIDATION.md).

## Next steps

TBD.
