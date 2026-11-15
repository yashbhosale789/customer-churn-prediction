# customer-churn-prediction

> **Result (placeholder, not measured yet):** Top 20% by risk captures X% of churners (Y x lift).

Status: not started. Plan: [docs/PLAN.md](docs/PLAN.md). Docs: [docs/README.md](docs/README.md).

## Business framing

A telecom loses revenue when customers leave. Retention offers cost money, so they should go to the customers most likely to churn. This project ranks customers by churn risk and picks a contact threshold from assumed costs.

## Results

| Model or method | Main metric | Lift over baseline |
|---|---|---|
| Baseline: Majority class, then logistic regression and a CART tree. | TBD | - |
| Final | TBD | TBD |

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
