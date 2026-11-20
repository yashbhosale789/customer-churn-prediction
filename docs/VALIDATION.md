# Validation: customer-churn-prediction

## Split

Stratified 5-fold CV on the training set. A 20% stratified hold-out test set is used once, at the end.

## Leakage check

Tick each once verified:

- [x] `customerID` is not a feature.
- [x] Imputing, scaling, encoding and SMOTE are fitted inside each CV fold.
- [ ] No column records something that happens after the churn decision.

## Metric

PR-AUC (primary). Also ROC-AUC, recall in the top 20% by risk, lift and calibration.

## Baseline

Majority class, then logistic regression and a CART tree.

## Success criteria

The final model beats logistic regression on CV PR-AUC and reaches at least 2.0x lift in the top 20%. If it doesn't, the README will say so.

## Common mistakes

- SMOTE applied before the split.
- Tuning on the test set.
- Accuracy as the headline metric.
