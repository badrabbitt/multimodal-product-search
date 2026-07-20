FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir '.[api]'
RUN python scripts/create_sample_data.py && PYTHONPATH=src python -m mps.cli build --catalog data/sample/catalog.csv --output artifacts/index
EXPOSE 8000
CMD ["uvicorn", "mps.api:app", "--host", "0.0.0.0", "--port", "8000"]
