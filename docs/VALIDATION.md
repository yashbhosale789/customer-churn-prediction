# Validation: customer-churn-prediction

## Split

Stratified 5-fold CV on the training set. A 20% stratified hold-out test set is used once, at the end.

## Leakage check

Tick each once verified:

- [ ] `customerID` is not a feature.
- [ ] Imputing, scaling, encoding and SMOTE are fitted inside each CV fold.
- [ ] No column records something that happens after the churn decision.

## Metric

PR-AUC (primary). Also ROC-AUC, recall in the top 20% by risk, lift and calibration.

## Baseline

Majority class, then logistic regression and a CART tree.

## Success criteria

Lift in the top 20% is above 1.0 and the final model's CV PR-AUC beats logistic regression, or the README says it does not.

## Common mistakes

- SMOTE applied before the split.
- Tuning on the test set.
- Accuracy as the headline metric.
