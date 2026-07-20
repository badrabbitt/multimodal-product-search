from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from .core import DeterministicEmbedder, ProductRecord, build_index, load_index, search


def records_from_csv(path: Path) -> list[ProductRecord]:
    with path.open(encoding="utf-8", newline="") as stream:
        return [ProductRecord(**row) for row in csv.DictReader(stream)]


def main() -> None:
    parser = argparse.ArgumentParser(description="Offline multimodal-product-search baseline")
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build")
    build.add_argument("--catalog", type=Path, required=True)
    build.add_argument("--output", type=Path, required=True)
    query = sub.add_parser("search")
    query.add_argument("--index", type=Path, required=True)
    query.add_argument("--query", required=True)
    query.add_argument("--category")
    query.add_argument("-k", type=int, default=5)
    args = parser.parse_args()
    encoder = DeterministicEmbedder()
    if args.command == "build":
        index = build_index(records_from_csv(args.catalog), encoder, args.output)
        print(json.dumps({"records": len(index.records), "output": str(args.output)}, ensure_ascii=False))
    else:
        print(json.dumps([result.__dict__ for result in search(load_index(args.index), args.query, encoder, args.k, args.category)], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
