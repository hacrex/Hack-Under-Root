"""Stage one reviewed photo from a pinned candidate without touching Blogger."""
import argparse
import hashlib
import json
from pathlib import Path
import re

import yaml
from content_parser import ID, catalog
from image_manifest import load_approved
from image_validator import validate


def stage(article, historical=False):
    rows = [i for i in catalog() if i["path"] == article]
    if len(rows) != 1:
        raise ValueError("Expected one archive article")
    item = rows[0]
    aid = item["meta"].get("id", "")
    if not ID.fullmatch(aid) or "duplicate ID" in item["errors"]:
        raise ValueError("Assign a unique stable article ID")
    path = Path(article)
    year = int(path.parent.name)
    if year <= 2024 and not historical:
        raise ValueError("Historical provenance confirmation required")
    pins = json.loads(Path("publishing/candidates.json").read_text(encoding="utf-8"))
    row, = pins[article]
    base = Path("assets/images") / str(year) / path.stem
    ext = {"JPEG": ".jpg", "PNG": ".png"}[row["format"]]
    if not re.fullmatch("[0-9a-f]{64}", row["sha256"]) or path.stem in (".", ".."):
        raise ValueError("Invalid candidate path")
    name = row["sha256"] + ext
    data = (base / "pending" / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != row["sha256"]:
        raise ValueError("Download differs from reviewed source")
    validate(data)
    target = base / name
    manifest = Path("publishing/images") / (aid + ".yaml")
    if target.exists() or manifest.exists():
        raise FileExistsError("Existing asset or manifest. Review manually")
    row.update(local_path=target.as_posix(), review_status="approved", generated_status="authentic")
    if historical:
        row["historical_review"] = "approved"
    with target.open("xb") as dest:
        dest.write(data)
    try:
        with manifest.open("x", encoding="utf-8") as out:
            yaml.safe_dump(row, out, allow_unicode=True)
        try:
            load_approved(manifest, year)
        except Exception:
            manifest.unlink()
            raise
    except Exception:
        target.unlink()
        raise
    return manifest


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("article")
    p.add_argument("--confirm-authentic-rights-and-relevance", action="store_true", required=True)
    p.add_argument("--confirm-historical-provenance", action="store_true")
    a = p.parse_args()
    print(stage(a.article, a.confirm_historical_provenance))
