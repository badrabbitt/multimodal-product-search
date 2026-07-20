from __future__ import annotations

import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".pytest_cache", ".ruff_cache", "__pycache__", ".venv", "raw", "index", "multimodal_product_search.egg-info"}


def main() -> None:
    output = ROOT / "artifacts/multimodal-product-search_portfolio_bundle.zip"
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in ROOT.rglob("*"):
            if not path.is_file() or path == output or any(part in SKIP for part in path.parts):
                continue
            archive.write(path, path.relative_to(ROOT))
    with zipfile.ZipFile(output) as archive:
        assert "README.md" in archive.namelist() and "reports/metrics.json" in archive.namelist()
    print(output)


if __name__ == "__main__":
    main()
