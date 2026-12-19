"""Eligibility for reviewed, undated test drafts. Never grants release approval."""
import hashlib
import json
from pathlib import Path


def reviewed_draft(item, mode):
    if mode not in {"draft", "sync", "preview"} or item["meta"].get("status") != "draft":
        return False
    if set(item["errors"]) != {"not approved", "missing verified ISO date"}:
        return False
    if any(k in item["meta"] for k in ("date", "publish_at", "date_verified", "blogger_post_id")):
        return False
    registry = Path("publishing/test-drafts.json")
    if not registry.is_file():
        return False
    pin = json.loads(registry.read_text(encoding="utf-8")).get(item["meta"]["id"])
    path = Path(item["path"])
    return bool(pin and pin["path"] == path.as_posix() and not path.is_symlink()
                and pin["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest())
