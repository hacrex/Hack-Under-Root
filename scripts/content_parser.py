import re
from pathlib import Path
from datetime import date
import yaml

def parse(path):
    raw = path.read_text(encoding="utf-8")
    meta = {}
    body = raw
    if raw.startswith("---\n"):
        parts = raw.split("---", 2)
        if len(parts) != 3:
            raise ValueError("Unclosed front matter")
        meta = yaml.safe_load(parts[1]) or {}
        body = parts[2].strip()
    else:
        for key in ("Date", "Category", "Status"):
            match = re.search(r"^\*\*" + key + r":\*\*\s*(.+)$", raw, re.M)
            if match:
                meta[key.lower()] = match.group(1).strip()
    if not isinstance(meta, dict):
        raise ValueError("Metadata must be a mapping")
    title = meta.get("title") or next(iter(re.findall(r"^#\s+(.+)$", body, re.M)), "")
    body = re.sub(r"^#\s+.+\n", "", body, count=1, flags=re.M)
    body = re.sub(r"^\*\*(Date|Category|Status|Author):\*\*.*$", "", body, flags=re.M).strip()
    errors = []
    if not title: errors.append("missing title")
    if len(body.split()) < 100: errors.append("short content")
    if meta.get("status") != "approved": errors.append("not approved")
    try:
        published = date.fromisoformat(str(meta.get("date", "")))
        if published.year != int(path.parent.name): errors.append("date/year mismatch")
    except ValueError:
        errors.append("missing verified ISO date")
    if not meta.get("id"): errors.append("missing stable ID")
    return {"path": str(path), "title": title, "body": body, "meta": meta, "errors": errors}

def discover(root):
    for folder in sorted(Path(root).iterdir()):
        if folder.is_dir() and re.fullmatch(r"20\d{2}", folder.name):
            for path in sorted(folder.glob("*.md")):
                if path.stem.lower() != "readme":
                    yield path
