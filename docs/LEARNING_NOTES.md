# Learning notes: customer-churn-prediction

Explain each result in your own words. This feeds the README.

## Phase 1: Exploratory analysis

Training set only (5,634 rows).

1. 26.5% of customers churned, so the classes are imbalanced: predicting "no churn" for everyone would be 73.5% accurate and find no churners.
2. Churn falls with tenure, from 52.2% in months 0-6 to 9.9% in months 49-72.
3. Month-to-month customers churn at 42.7%, against 11.1% on one-year and 2.9% on two-year contracts. This is an association: it does not show that moving someone to a longer contract would keep them.

## Phase 2: Dumb baseline and simple models

## Phase 3: Class weights vs SMOTE

## Phase 4: Gradient boosting and early stopping

## Phase 5: PR curves, lift, gain, calibration

## Phase 6: Cost-based decisions

## Phase 7: Explainability

## Phase 8: Presenting predictions
