# Experiment log: customer-churn-prediction

One row per run. Record failures too.

| Date | Phase | Model or method | Split | Seed | Main metric | Notes |
|---|---|---|---|---|---|---|
| 2026-12-22 | 2 | Majority class | 5-fold CV, training set | 42 | PR-AUC 0.265 +/- 0.000 | ROC-AUC 0.500, accuracy 0.735 |
| 2026-12-22 | 2 | Logistic regression | 5-fold CV, training set | 42 | PR-AUC 0.662 +/- 0.019 | ROC-AUC 0.846. Best baseline |
| 2026-12-22 | 2 | CART tree (depth 5, min leaf 50, untuned) | 5-fold CV, training set | 42 | PR-AUC 0.618 +/- 0.021 | ROC-AUC 0.830 |
