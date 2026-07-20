# QA checklist

| Gate | Status | Evidence |
|---|---|---|
| Business problem/non-goals/architecture | PASS | `README.md`, `docs/project_spec.md`, `docs/architecture.md` |
| Legal source/manifest/data dictionary | PASS for synthetic sample | `data/README.md`, `data_dictionary.csv`, `THIRD_PARTY_NOTICES.md` |
| Baseline + persistence + filter + duplicate | PASS | `src/mps/core.py`, `make build` output |
| 100-query evaluation | PASS, constrained sample | `reports/metrics.json` (`query_count: 100`) |
| Variant comparison | PARTIAL | only baseline measured; OpenCLIP weights/data unavailable by design |
| Invalid image handling | PARTIAL | data contract specified; text-only sample cannot exercise image decoder |
| Unit/API smoke tests | PASS | `3 passed` from `make test` |
| Lint | PASS | `All checks passed!` from `make lint` |
| API smoke | PASS | live `GET /health` and `/search` on port 8010 |
| Bundle opens | PASS | `unzip -t` output, no errors |
| Docker build and health smoke | PASS | `docker build -t mps-ai10:local .`; container returned `status: ok` on port 8011 |
