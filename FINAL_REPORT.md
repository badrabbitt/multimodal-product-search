# Final report — AI-10 Multimodal Product Search

## Outcome

Implemented and executed an offline-first retrieval product: deterministic Vietnamese text baseline, persisted vectors/metadata, category filters, duplicate grouping, CLI, FastAPI health/search, Docker definition, CI, sample generator and evaluation.

## Measured result

The 2026-07-20 CPU run used 10 synthetic catalog listings and exactly 100 templated Vietnamese queries. `Recall@1/5/10=1.0`, `MRR=1.0`, `nDCG@10=1.0`, duplicate precision/recall `1.0` on one declared exact-content pair, p50 `0.027459 ms`, p95 `0.029333 ms`, and index size `10,368 bytes`. Full machine-readable evidence is `reports/metrics.json`.

These figures are intentionally narrow: queries mirror catalog descriptions and are suitable only for an offline pipeline smoke check. They do not establish OpenCLIP, image-to-text, real product-catalog, or production latency quality. No OpenCLIP weights nor a large licensed image dataset were downloaded.

## Validation

`make data build evaluate test lint bundle` succeeded after one test-data newline correction and lint formatting correction. ZIP integrity and a live Uvicorn API smoke (`/health`, `/search`) succeeded. `docker build -t mps-ai10:local .` and a container health smoke on port 8011 also succeeded (the first probe raced startup; the next returned `status: ok`).

## Trade-offs and next work

Replace synthetic data with a licensed image dataset plus manifest/checksums; implement OpenCLIP image/text provider and compare it on a group-held-out, independently reviewed 100+ query set; add Pillow decode/reject testing for invalid images; benchmark FAISS/Qdrant and container build/load under a fixed machine profile.
