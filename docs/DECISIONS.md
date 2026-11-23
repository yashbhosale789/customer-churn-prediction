# Decisions: customer-churn-prediction

| Topic | Decision or open question |
|---|---|
| Retention offer cost and customer value | Placeholders, not real figures: offer cost 50, customer value 500, offer retains 30% of would-be churners. |
| Blank `TotalCharges` | Fill with 0. In the training set all 8 blank rows have tenure 0, so nothing has been billed yet. |
| Final model | LightGBM, by CV PR-AUC (0.668 against 0.662 for logistic regression). The gap is smaller than the fold-to-fold spread, so logistic regression would be a reasonable simpler choice. |
| Contact threshold | 0.35, the most profitable on out-of-fold training predictions (theoretical break-even 0.333). Depends heavily on the assumed numbers. |
| Dashboard tool | Streamlit instead of Power BI, which is not installed. |
| CI has no data | Tests use tiny synthetic frames. Data is never committed. |
| Class weights or SMOTE | Neither. Phase 3 CV PR-AUC: none 0.662, class weights 0.660, SMOTE 0.658. Both raise recall at 0.5 but worsen the Brier score, so keep true class proportions and set the threshold from costs in Phase 6. |
