"""Small, deterministic retrieval primitives used by the offline demo and tests."""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, List, Optional

import numpy as np


@dataclass(frozen=True)
class ProductRecord:
    product_id: str
    title: str
    category: str
    image_path: str
    description_vi: str


@dataclass(frozen=True)
class SearchResult:
    product_id: str
    title: str
    category: str
    score: float


def _tokens(value: str) -> List[str]:
    normalized = unicodedata.normalize("NFKC", value).lower()
    return re.findall(r"[\\wÀ-ỹ]+", normalized, flags=re.UNICODE)


class DeterministicEmbedder:
    """Feature-hashing encoder: reproducible CPU baseline, not a semantic CLIP claim."""

    def __init__(self, dimensions: int = 256) -> None:
        if dimensions < 8:
            raise ValueError("dimensions must be at least 8")
        self.dimensions = dimensions

    def encode_text(self, value: str) -> np.ndarray:
        vector = np.zeros(self.dimensions, dtype=np.float32)
        tokens = _tokens(value)
        if not tokens:
            return vector
        for token in tokens:
            digest = hashlib.sha256(token.encode("utf-8")).digest()
            bucket = int.from_bytes(digest[:4], "big") % self.dimensions
            vector[bucket] += 1.0 if digest[4] % 2 else -1.0
        norm = np.linalg.norm(vector)
        return vector if norm == 0 else vector / norm

    def encode_record(self, record: ProductRecord) -> np.ndarray:
        return self.encode_text(" ".join([record.title, record.category, record.description_vi]))


class PersistedIndex:
    def __init__(self, records: List[ProductRecord], embeddings: np.ndarray, directory: Path) -> None:
        self.records, self.embeddings, self.directory = records, embeddings, directory

    def duplicate_groups(self, threshold: float = 0.98) -> List[List[str]]:
        groups: List[List[str]] = []
        used: set[int] = set()
        for left in range(len(self.records)):
            if left in used:
                continue
            group = [self.records[left].product_id]
            left_vector = _duplicate_vector(self.records[left])
            for right in range(left + 1, len(self.records)):
                right_vector = _duplicate_vector(self.records[right])
                if float(left_vector @ right_vector) >= threshold:
                    group.append(self.records[right].product_id)
                    used.add(right)
            if len(group) > 1:
                groups.append(group)
        return groups


def _duplicate_vector(record: ProductRecord) -> np.ndarray:
    """Use listing content only, avoiding seller-specific title wording in duplicate checks."""
    return DeterministicEmbedder(dimensions=256).encode_text(record.description_vi)


def build_index(records: Iterable[ProductRecord], embedder: DeterministicEmbedder, directory: Path) -> PersistedIndex:
    materialized = list(records)
    if not materialized:
        raise ValueError("cannot build an empty index")
    directory.mkdir(parents=True, exist_ok=True)
    embeddings = np.vstack([embedder.encode_record(record) for record in materialized])
    np.save(directory / "embeddings.npy", embeddings)
    (directory / "records.json").write_text(json.dumps([asdict(record) for record in materialized], ensure_ascii=False, indent=2), encoding="utf-8")
    return PersistedIndex(materialized, embeddings, directory)


def load_index(directory: Path) -> PersistedIndex:
    records = [ProductRecord(**item) for item in json.loads((directory / "records.json").read_text(encoding="utf-8"))]
    return PersistedIndex(records, np.load(directory / "embeddings.npy"), directory)


def search(index: PersistedIndex, query: str, embedder: DeterministicEmbedder, k: int = 10, category: Optional[str] = None) -> List[SearchResult]:
    if k < 1:
        raise ValueError("k must be positive")
    query_vector = embedder.encode_text(query)
    candidates = [(record, float(index.embeddings[position] @ query_vector)) for position, record in enumerate(index.records) if category is None or record.category == category]
    return [SearchResult(record.product_id, record.title, record.category, score) for record, score in sorted(candidates, key=lambda item: (-item[1], item[0].product_id))[:k]]
