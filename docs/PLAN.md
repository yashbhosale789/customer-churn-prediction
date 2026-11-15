# Plan: customer-churn-prediction

**Goal:** fill in this headline honestly: Top 20% by risk captures X% of churners (Y x lift).

**Priority:** High. **Pinned:** yes. **Hours:** 14-16. **Target dates:** 28 Dec 2026 - 10 Jan 2027.

**How to work:** one new concept per session. Review each phase for correctness, leakage and evaluation mistakes before moving on.

Read [VALIDATION.md](VALIDATION.md) before Phase 1. Open choices are in [DECISIONS.md](DECISIONS.md).

Tests marked `skip` in `tests/test_core.py` define what a function must do. Remove the marker when you reach the phase it names.

## Phase 0: Set up

- [x] Create a virtual environment and `pip install -r requirements.txt`
- [x] Download the data ([data/README.md](../data/README.md))
- [x] Run `ruff check .` and `python -m pytest`: smoke tests pass, core tests skip
- [x] Read the README draft and correct the problem, metric and success criteria

## Phase 1: EDA

**Concept:** Exploratory analysis  
**Files:** `notebooks/01_eda.ipynb`, `src/features.py`

- [ ] First, split off the 20% test set and do not look at it again.
- [ ] Report the churn rate.
- [ ] Find the blank `TotalCharges` rows and decide how to fill them.
- [ ] Plot churn against tenure and contract type.

**Done when:** `clean` test passes and three findings are written in LEARNING_NOTES.md.  
**Watch for:** `customerID` used as a feature.

## Phase 2: Baselines

**Concept:** Dumb baseline and simple models  
**Files:** `notebooks/02_baseline.ipynb`

- [ ] Score the majority class.
- [ ] Fit logistic regression in a Pipeline.
- [ ] Fit a CART decision tree.

**Done when:** Three rows with CV PR-AUC in EXPERIMENTS.md.  
**Watch for:** Accuracy as the headline metric.

## Phase 3: Imbalance

**Concept:** Class weights vs SMOTE  
**Files:** `notebooks/03_modeling.ipynb`

- [ ] Fit with class weights.
- [ ] Fit with SMOTE inside an `imblearn` Pipeline.
- [ ] Compare on the same folds.

**Done when:** Comparison logged and a choice recorded in DECISIONS.md.  
**Watch for:** SMOTE before the split.

## Phase 4: LightGBM

**Concept:** Gradient boosting and early stopping  
**Files:** `src/train.py`, `notebooks/03_modeling.ipynb`

- [ ] Train LightGBM with early stopping on a validation fold.
- [ ] Tune a few parameters.
- [ ] Move training into `src/train.py`.

**Done when:** `python -m src.train` runs and reports CV PR-AUC.  
**Watch for:** Tuning on the test set.

## Phase 5: Evaluation

**Concept:** PR curves, lift, gain, calibration  
**Files:** `src/evaluate.py`, `reports/figures/`

- [ ] Implement `lift_at_k`.
- [ ] Plot PR, lift, gain and calibration.
- [ ] Run the test set once.

**Done when:** Lift test passes and the figures are saved.  
**Watch for:** Re-tuning after seeing the test result.

## Phase 6: Business threshold

**Concept:** Cost-based decisions  
**Files:** `notebooks/03_modeling.ipynb`, `docs/DECISIONS.md`

- [ ] State offer cost and customer value.
- [ ] Compute expected profit per threshold and pick the best.

**Done when:** Threshold and assumptions are in the README.  
**Watch for:** Using 0.5 without a reason.

## Phase 7: SHAP

**Concept:** Explainability  
**Files:** `notebooks/03_modeling.ipynb`, `reports/figures/`

- [ ] Save a summary plot.
- [ ] Explain 3 individual customers in plain words.

**Done when:** Four figures saved.  
**Watch for:** Reading SHAP values as causal effects.

## Phase 8: Power BI dashboard

**Concept:** Presenting predictions  
**Files:** `reports/figures/`

- [ ] Export predictions and segments to CSV under `data/`.
- [ ] Build the dashboard (your step).
- [ ] Screenshot it into the README.

**Done when:** Screenshots appear in the README.

## Finish

- [ ] Dumb baseline reported, with lift over it
- [ ] Leakage check stated in the README
- [ ] Seeds fixed, requirements pinned, no data in git
- [ ] CI passes and no `skip` markers remain for finished work
- [ ] Colab badge or small Streamlit demo
- [ ] README polished (cap about 2 hours)
