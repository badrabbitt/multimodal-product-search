.PHONY: setup data build evaluate test lint demo clean-safe bundle
setup:
	python3 -m pip install -e '.[dev,api]'
data:
	python3 scripts/create_sample_data.py
build:
	PYTHONPATH=src python3 -m mps.cli build --catalog data/sample/catalog.csv --output artifacts/index
evaluate:
	PYTHONPATH=src python3 scripts/evaluate.py
test:
	python3 -m pytest -q
lint:
	python3 -m ruff check src tests scripts
demo:
	PYTHONPATH=src uvicorn mps.api:app --host 127.0.0.1 --port 8000
clean-safe:
	find artifacts -mindepth 1 -maxdepth 1 -type f -delete
bundle:
	python3 scripts/bundle.py
