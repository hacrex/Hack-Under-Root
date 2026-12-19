"""Parse the archive without promoting incomplete or previously published entries."""
import re
from collections import Counter
from datetime import date, datetime
from pathlib import Path

import yaml

ID = re.compile(r"[A-Za-z0-9_-]{1,80}")
PLACEHOLDERS = (
    "This article explores the fundamental concepts of",
    "Generated for the Hack Under Root Archive.",
    "Stay tuned for more deep dives into the history and future of cybersecurity",
)


def parse(path):
    raw = path.read_text(encoding="utf-8-sig")
    meta, body = {}, raw
    if raw.startswith("---\n"):
        end = re.search(r"^---[ \t]*$", raw[4:], re.M)
        if not end:
            raise ValueError("Unclosed front matter")
        meta = yaml.safe_load(raw[4:4 + end.start()])
        if not isinstance(meta, dict):
            raise ValueError("Metadata must be a mapping")
        body = raw[4 + end.end():].strip()
    else:
        for key in ("Date", "Category", "Status"):
            match = re.search(r"^\*\*" + key + r":\*\*[ \t]*(.+)$", raw, re.M)
            if match:
                meta[key.lower()] = match.group(1).strip()
    heading = re.match(r"^# +(.+)", body)
    title = meta.get("title") or (heading[1] if heading else "")
    if heading:
        body = body[heading.end():].strip()
    body = re.sub(r"^(?:\*\*(?:Date|Category|Status|Author):\*\*.*\n)+", "", body).strip()
    errors = []
    if not isinstance(title, str) or not title.strip():
        errors.append("missing title")
    if any(text in body for text in PLACEHOLDERS):
        errors.append("archive placeholder")
    if len(body.split()) < 100:
        errors.append("short content")
    if meta.get("blogger_post_id") or meta.get("status") == "published":
        errors.append("already on Blogger")
    elif meta.get("status") != "approved":
        errors.append("not approved")
    try:
        published = date.fromisoformat(str(meta.get("date", "")))
        if published.year != int(path.parent.name):
            errors.append("date/year mismatch")
    except ValueError:
        errors.append("missing verified ISO date")
    if not isinstance(meta.get("id"), str) or not ID.fullmatch(meta["id"]):
        errors.append("missing or invalid stable ID")
    return {"path": str(path), "title": title, "body": body, "meta": meta, "errors": errors}


def publication_time(item):
    meta = item["meta"]
    stamp = datetime.fromisoformat(str(meta.get("publish_at", "")))
    if stamp.tzinfo is None or stamp.date().isoformat() != str(meta.get("date")):
        raise ValueError("Expected offset timestamp matching the archive date")
    if meta.get("date_verified") is not True:
        raise ValueError("Verify the publication date before releasing")
    return stamp


def discover(root):
    for folder in sorted(Path(root).iterdir()):
        if folder.is_dir() and re.fullmatch(r"20\d{2}", folder.name):
            for path in sorted(folder.glob("*.md")):
                if path.stem.lower() != "readme":
                    yield path


def catalog(root="."):
    items = []
    for path in discover(root):
        try:
            items.append(parse(path))
        except (ValueError, OSError, yaml.YAMLError) as exc:
            items.append(dict(path=str(path), meta={}, title="", body="",
                              errors=["parse failure: " + type(exc).__name__]))
    counts = Counter(str(item["meta"].get("id")) for item in items)
    for item in items:
        aid = item["meta"].get("id")
        if aid and counts[str(aid)] > 1:
            item["errors"].append("duplicate ID")
    return items
