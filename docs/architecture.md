# Architecture

The runtime accepts catalog metadata with optional image paths. A provider exposes text/image embeddings; the checked-in baseline is deterministic hashing, while OpenCLIP is a separately installed variant. Vectors and records are persisted atomically enough for local rebuilds as `.npy` and JSON; production should use FAISS IVF/HNSW or Qdrant with versioned collections.

```mermaid
sequenceDiagram
  participant Job as Batch job
  participant Check as Validator
  participant Index as Persisted index
  participant API as FastAPI
  Job->>Check: CSV + image path
  Check->>Index: valid records + vectors
  API->>Index: load vectors/metadata
  API->>API: filter then cosine rank
```

Failure contract: missing index returns HTTP 503; invalid `q` returns FastAPI 422; an ingest implementation must record invalid images in a reject manifest and continue valid records.
