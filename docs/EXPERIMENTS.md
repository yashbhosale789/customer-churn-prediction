# Experiment log: customer-churn-prediction

One row per run. Record failures too.

| Date | Phase | Model or method | Split | Seed | Main metric | Notes |
|---|---|---|---|---|---|---|
| 2026-12-22 | 2 | Majority class | 5-fold CV, training set | 42 | PR-AUC 0.265 +/- 0.000 | ROC-AUC 0.500, accuracy 0.735 |
| 2026-12-22 | 2 | Logistic regression | 5-fold CV, training set | 42 | PR-AUC 0.662 +/- 0.019 | ROC-AUC 0.846. Best baseline |
| 2026-12-22 | 2 | CART tree (depth 5, min leaf 50, untuned) | 5-fold CV, training set | 42 | PR-AUC 0.618 +/- 0.021 | ROC-AUC 0.830 |
| 2026-12-22 | 3 | Logistic regression + class weights | 5-fold CV, training set | 42 | PR-AUC 0.660 +/- 0.019 | ROC-AUC 0.846, Brier 0.165, recall@0.5 0.80. No PR-AUC gain. No handling: Brier 0.135, recall@0.5 0.54 |
| 2026-12-22 | 3 | Logistic regression + SMOTE | 5-fold CV, training set | 42 | PR-AUC 0.658 +/- 0.022 | ROC-AUC 0.845, Brier 0.162, recall@0.5 0.79. No PR-AUC gain. No handling: Brier 0.135, recall@0.5 0.54 |
| 2026-12-22 | 4 | LightGBM (num_leaves 7, lr 0.05, min_child 100) | 5-fold CV, 15% of each training fold for early stopping | 42 | PR-AUC 0.668 +/- 0.021 | Best of 16 grid rows, so slightly optimistic. +0.006 over logistic regression, ahead in 4 of 5 folds |
| 2026-12-22 | 5 | Logistic regression | Test set, used once | 42 | PR-AUC 0.634 | Lift@20% 2.48 |
| 2026-12-22 | 5 | LightGBM (final) | Test set, used once | 42 | PR-AUC 0.654 | Lift@20% 2.54 |
