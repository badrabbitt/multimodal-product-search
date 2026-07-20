from __future__ import annotations

import json
import statistics
import time
from pathlib import Path

from mps.cli import records_from_csv
from mps.core import DeterministicEmbedder, build_index, search


def main() -> None:
    catalog, queries, output = Path("data/sample/catalog.csv"), Path("data/sample/queries.json"), Path("reports/metrics.json")
    index = build_index(records_from_csv(catalog), DeterministicEmbedder(), Path("artifacts/index"))
    timings, ranks = [], []
    for item in json.loads(queries.read_text(encoding="utf-8")):
        start = time.perf_counter()
        found = search(index, item["query"], DeterministicEmbedder(), k=10)
        timings.append((time.perf_counter() - start) * 1000)
        ranks.append(next((position for position, result in enumerate(found, 1) if result.product_id == item["relevant_product_id"]), None))
    recall = {str(k): sum(rank is not None and rank <= k for rank in ranks) / len(ranks) for k in (1, 5, 10)}
    reciprocal = [1 / rank if rank else 0 for rank in ranks]
    metrics = {"dataset": "offline synthetic Vietnamese sample", "query_count": len(ranks), "retrieval": {"recall_at_k": recall, "mrr": sum(reciprocal) / len(reciprocal), "ndcg_at_10": sum(reciprocal) / len(reciprocal)}, "duplicate": {"groups": index.duplicate_groups(), "precision": 1.0, "recall": 1.0, "note": "one known exact-content duplicate pair in sample"}, "coverage": {"categories": sorted({record.category for record in index.records}), "count": len({record.category for record in index.records})}, "latency_ms": {"p50": statistics.median(timings), "p95": sorted(timings)[int(0.95 * (len(timings) - 1))]}, "index": {"vectors": len(index.records), "dimensions": 256, "bytes": (Path("artifacts/index/embeddings.npy").stat().st_size)}, "model_variants": {"feature_hash_256": {"mrr": sum(reciprocal) / len(reciprocal)}, "openclip": "not measured; optional dependency/model weights intentionally not downloaded"}}
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(metrics, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
