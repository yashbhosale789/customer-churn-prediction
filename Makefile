.PHONY: setup lint test train evaluate

setup:
	pip install -r requirements.txt

lint:
	ruff check .

test:
	python -m pytest

train:
	python -m src.train

evaluate:
	python -m src.evaluate
