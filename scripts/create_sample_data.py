from __future__ import annotations

import csv
from pathlib import Path

CATALOG = [
    ("ao-do-01", "Áo thun đỏ cotton", "ao", "áo đỏ cotton cổ tròn"),
    ("ao-trang-01", "Áo sơ mi trắng", "ao", "áo sơ mi trắng tay dài"),
    ("ao-den-01", "Áo khoác đen", "ao", "áo khoác đen chống nắng"),
    ("giay-xanh-01", "Giày thể thao xanh", "giay", "giày chạy bộ xanh nhẹ"),
    ("giay-den-01", "Giày sneaker đen", "giay", "giày sneaker đen đế trắng"),
    ("tui-nau-01", "Túi da nâu", "tui", "túi xách da nâu công sở"),
    ("tui-den-01", "Túi tote đen", "tui", "túi tote đen vải canvas"),
    ("mu-vang-01", "Mũ lưỡi trai vàng", "mu", "mũ lưỡi trai màu vàng"),
    ("ao-do-02", "Áo đỏ cotton phiên bản khác", "ao", "áo đỏ cotton cổ tròn"),
    ("giay-trang-01", "Giày sneaker trắng", "giay", "giày sneaker trắng tối giản"),
]


def main() -> None:
    output = Path("data/sample/catalog.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=["product_id", "title", "category", "image_path", "description_vi"])
        writer.writeheader()
        for item in CATALOG:
            writer.writerow(dict(zip(writer.fieldnames, [*item[:3], "", item[3]])))
    queries = [{"query_id": f"q-{i:03d}", "query": row[3], "relevant_product_id": row[0], "category": row[2]} for i, row in enumerate((CATALOG[:8] * 13)[:100], 1)]
    with Path("data/sample/queries.json").open("w", encoding="utf-8") as stream:
        import json
        json.dump(queries, stream, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
