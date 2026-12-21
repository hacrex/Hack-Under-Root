import hashlib
import json
from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from editorial_gate import require_review

def test_review_is_revision_specific(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    path = Path("article.md")
    path.write_text("original")
    Path("publishing").mkdir()
    registry = Path("publishing/editorial-reviews.json")
    item = {"path": str(path), "meta": {"id": "one"}}
    registry.write_text("{}")
    with pytest.raises(ValueError):
        require_review(item)
    checks = dict.fromkeys(("accuracy", "usefulness", "voice", "originality", "sources", "chronology", "rights", "format"), True)
    row = {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "reviewer": "test reviewer", "checks": checks}
    registry.write_text(json.dumps({"one": row}))
    with pytest.raises(ValueError):
        require_review(item)
    checks["depth"] = True
    registry.write_text(json.dumps({"one": row}))
    require_review(item)
    checks["accuracy"] = False
    registry.write_text(json.dumps({"one": row}))
    with pytest.raises(ValueError):
        require_review(item)
    checks["accuracy"] = True
    registry.write_text(json.dumps({"one": row}))
    path.write_text("changed")
    with pytest.raises(ValueError):
        require_review(item)
