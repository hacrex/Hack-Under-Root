"""Check the same image and attribution contract for Pages and Blogger."""
import hashlib
import re
from pathlib import Path
import yaml
from image_html import https
from image_validator import approved, validate, MAX_BYTES
from image_discovery import LICENSES


def load_approved(path, year, root="."):
    m = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    if not isinstance(m, dict) or not approved(m, year):
        raise ValueError("Image approval required")
    if m.get("license") not in LICENSES or not m.get("license_url") or not m.get("alt"):
        raise ValueError("Missing license or alt text")
    https(m["license_url"])
    https(m["source_page"])
    if year <= 2024:
        stamp = re.search(r"\b(19\d{2}|20\d{2})\b", str(m.get("source_date")))
        if not stamp or int(stamp[0]) > year:
            raise ValueError("Historical source date missing or too recent")
    if not re.fullmatch(r"[a-f0-9]{64}", m["sha256"]):
        raise ValueError("Invalid digest")
    relative = Path(m["local_path"])
    if (len(relative.parts) != 5 or relative.parts[:3] != ("assets", "images", str(year))
            or relative.parts[3] in ("pending", "..") or relative.stem != m["sha256"]):
        raise ValueError("Expected assets/images/YEAR/ARTICLE/SHA256.ext")
    asset = Path(root).resolve() / relative
    if asset.resolve() != asset or asset.stat().st_size > MAX_BYTES:
        raise ValueError("Linked or oversized file")
    data = asset.read_bytes()
    if hashlib.sha256(data).hexdigest() != m["sha256"]:
        raise ValueError("Image digest mismatch")
    info = validate(data)
    if relative.suffix.lower() not in {"JPEG": (".jpg", ".jpeg"), "PNG": (".png",)}[info["format"]]:
        raise ValueError("Image file extension mismatch")
    return m, data, info
