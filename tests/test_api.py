from pathlib import Path

from fastapi.testclient import TestClient

from mps.api import app
from mps.cli import records_from_csv
from mps.core import DeterministicEmbedder, build_index


def test_health_and_search(tmp_path: Path, monkeypatch) -> None:
    catalog = tmp_path / "catalog.csv"
    catalog.write_text("product_id,title,category,image_path,description_vi\na,Áo đỏ,ao,,áo đỏ cotton\n", encoding="utf-8")
    build_index(records_from_csv(catalog), DeterministicEmbedder(), tmp_path / "index")
    monkeypatch.setenv("MPS_INDEX_DIR", str(tmp_path / "index"))
    client = TestClient(app)
    assert client.get("/health").json()["status"] == "ok"
    assert client.get("/search", params={"q": "áo đỏ"}).json()["results"][0]["product_id"] == "a"
