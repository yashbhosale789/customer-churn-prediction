# Decisions: customer-churn-prediction

| Topic | Decision or open question |
|---|---|
| Retention offer cost and customer value | Not given in the source plan. Write your assumed numbers here before Phase 6. |
| Blank `TotalCharges` | Fill with 0. In the training set all 8 blank rows have tenure 0, so nothing has been billed yet. |
| CI has no data | Tests use tiny synthetic frames. Data is never committed. |
| Class weights or SMOTE | Decide from the Phase 3 comparison. |
