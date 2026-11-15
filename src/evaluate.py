"""Metrics, lift and threshold."""

import numpy as np


def lift_at_k(y_true: np.ndarray, y_score: np.ndarray, k: float = 0.2) -> float:
    """Churn rate in the top k share by score, divided by the overall churn rate."""
    raise NotImplementedError


def main() -> None:
    """Entry point for `python -m ...`."""
    raise NotImplementedError("Write this in Phase 5 of docs/PLAN.md")


if __name__ == "__main__":
    main()
