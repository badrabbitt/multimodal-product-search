from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException, Query

from .core import DeterministicEmbedder, load_index, search

app = FastAPI(title="Multimodal Product Search", version="0.1.0")


def _index_path() -> Path:
    return Path(os.environ.get("MPS_INDEX_DIR", "artifacts/index"))


@app.get("/health")
def health() -> dict[str, object]:
    directory = _index_path()
    return {"status": "ok" if (directory / "embeddings.npy").exists() else "not_ready", "index_dir": str(directory)}


@app.get("/search")
def text_search(q: str = Query(min_length=1, max_length=500), k: int = Query(default=5, ge=1, le=50), category: Optional[str] = None) -> dict[str, object]:
    try:
        results = search(load_index(_index_path()), q, DeterministicEmbedder(), k=k, category=category)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail="index is not built") from exc
    return {"query": q, "results": [result.__dict__ for result in results]}
