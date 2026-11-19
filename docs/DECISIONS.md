# Decisions: customer-churn-prediction

| Topic | Decision or open question |
|---|---|
| Retention offer cost and customer value | Not given in the source plan. Write your assumed numbers here before Phase 6. |
| Blank `TotalCharges` | Fill with 0. In the training set all 8 blank rows have tenure 0, so nothing has been billed yet. |
| Final model | LightGBM, by CV PR-AUC (0.668 against 0.662 for logistic regression). The gap is smaller than the fold-to-fold spread, so logistic regression would be a reasonable simpler choice. |
| CI has no data | Tests use tiny synthetic frames. Data is never committed. |
| Class weights or SMOTE | Neither. Phase 3 CV PR-AUC: none 0.662, class weights 0.660, SMOTE 0.658. Both raise recall at 0.5 but worsen the Brier score, so keep true class proportions and set the threshold from costs in Phase 6. |
