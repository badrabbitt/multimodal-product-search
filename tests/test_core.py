from pathlib import Path

from mps.core import DeterministicEmbedder, ProductRecord, build_index, search


def test_search_returns_matching_product_first(tmp_path: Path) -> None:
    records = [
        ProductRecord("red-shirt", "Áo thun đỏ", "ao", "", "áo đỏ cotton"),
        ProductRecord("blue-shoe", "Giày xanh", "giay", "", "giày thể thao xanh"),
    ]
    embedder = DeterministicEmbedder(dimensions=32)
    index = build_index(records, embedder, tmp_path / "index")

    results = search(index, "áo đỏ cotton", embedder, k=2, category="ao")

    assert results[0].product_id == "red-shirt"
    assert (tmp_path / "index" / "embeddings.npy").exists()


def test_duplicate_detection_groups_identical_content(tmp_path: Path) -> None:
    records = [
        ProductRecord("a", "Áo đỏ", "ao", "", "áo đỏ cotton"),
        ProductRecord("b", "Áo đỏ bản sao", "ao", "", "áo đỏ cotton"),
        ProductRecord("c", "Giày", "giay", "", "giày xanh"),
    ]
    embedder = DeterministicEmbedder(dimensions=32)
    index = build_index(records, embedder, tmp_path / "index")

    groups = index.duplicate_groups(threshold=0.999)

    assert ["a", "b"] in groups
