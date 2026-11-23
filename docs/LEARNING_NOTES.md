# Learning notes: customer-churn-prediction

Explain each result in your own words. This feeds the README.

## Phase 1: Exploratory analysis

Training set only (5,634 rows).

1. 26.5% of customers churned, so the classes are imbalanced: predicting "no churn" for everyone would be 73.5% accurate and find no churners.
2. Churn falls with tenure, from 52.2% in months 0-6 to 9.9% in months 49-72.
3. Month-to-month customers churn at 42.7%, against 11.1% on one-year and 2.9% on two-year contracts. This is an association: it does not show that moving someone to a longer contract would keep them.

## Phase 2: Dumb baseline and simple models

1. The majority class scores 73.5% accuracy but only 0.265 PR-AUC, which is the churn rate. Accuracy hides that it finds no churners.
2. Logistic regression (0.662) beats the tree (0.618), so it is the model to beat. The tree was not tuned.
3. Scaling and encoding sit inside the Pipeline, so each fold learns them from its own training part only.

## Phase 3: Class weights vs SMOTE

1. Neither method improved ranking: PR-AUC stayed at about 0.66.
2. Both raised recall at 0.5 from 0.54 to about 0.80 and lowered precision from 0.65 to about 0.52. Lowering the threshold makes the same kind of trade.
3. Both made the Brier score worse, so the predicted probabilities are less trustworthy. That matters for the cost calculation in Phase 6.

## Phase 4: Gradient boosting and early stopping

1. Early stopping watches data held out from the training fold and stops adding trees when it stops improving. Watching the scoring fold instead would leak it into the model.
2. Small trees did best (7 leaves, at least 100 rows per leaf).
3. LightGBM (0.668) is only slightly ahead of logistic regression (0.662). A more complex model is not automatically much better.

## Phase 5: PR curves, lift, gain, calibration

1. Contacting the riskiest 20% reaches 51% of churners, 2.54 times what random contact would reach.
2. Test PR-AUC (0.654) is a little below CV (0.668). I did not change anything after seeing it.
3. The calibration curve stays close to the diagonal, so a predicted 0.6 means roughly 60% churn. The cost calculation in Phase 6 depends on that.

## Phase 6: Cost-based decisions

1. Contacting someone pays off when churn probability x 30% x 500 exceeds 50, which is a probability above 0.333. The best threshold in the data was 0.35.
2. Using 0.5 would leave money on the table: 10,117 against 12,141 per 1,000 customers.
3. The answer depends on the assumed costs more than on the model.

## Phase 7: Explainability

1. A SHAP value is how far one field moved one customer's prediction from the average, in log-odds.
2. Contract, tenure and monthly charges matter most to this model.
3. These are not causal effects. Fiber internet raising the score does not mean removing fiber would keep the customer.

## Phase 8: Presenting predictions

1. The dashboard answers who to contact first, not how the model works.
2. Every customer shown was scored by a model that did not train on them, so the churn rate per risk band is a fair check.
3. High-risk customers churned at 58%, against 6% for low-risk ones.
