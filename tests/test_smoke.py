import importlib

import pytest

MODULES = [
    "numpy",
    "pandas",
    "matplotlib",
    "sklearn",
    "lightgbm",
    "shap",
    "imblearn",
    "src.features",
    "src.train",
    "src.evaluate",
]


@pytest.mark.parametrize("name", MODULES)
def test_imports(name):
    importlib.import_module(name)
