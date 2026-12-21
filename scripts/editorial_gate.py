"""Fail closed on unreviewed article revisions before remote writes."""
import hashlib
import json
from pathlib import Path

CHECKS = ("accuracy", "usefulness", "voice", "originality", "sources",
          "chronology", "rights", "format", "depth")


def require_review(item):
    path = Path(item["path"])
    registry = Path("publishing/editorial-reviews.json")
    reviews = json.loads(registry.read_text(encoding="utf-8"))
    row = reviews.get(item["meta"]["id"], {})
    if (row.get("path") != path.as_posix()
        or row.get("sha256") != hashlib.sha256(path.read_bytes()).hexdigest()
        or not isinstance(row.get("reviewer"), str) or not row["reviewer"].strip()
        or any(row.get("checks", {}).get(k) is not True for k in CHECKS)):
        raise ValueError("Editorial review required for this exact revision")
