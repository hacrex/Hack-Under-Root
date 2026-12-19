import hashlib
import re
from pathlib import Path
import yaml
from image_validator import approved,validate
from image_discovery import LICENSES

def load_approved(path, year, root="."):
    m=yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    if not isinstance(m,dict) or not approved(m,year):
        raise ValueError("Image approval required")
    if m.get("license") not in LICENSES or not m.get("license_url") or not m.get("alt"):
        raise ValueError("Missing license or alt text")
    if not re.fullmatch(r"[a-f0-9]{64}",m["sha256"]):
        raise ValueError("Invalid digest")
    base=(Path(root)/"assets/images"/str(year)).resolve()
    asset=(Path(root)/m["local_path"]).resolve()
    if not asset.is_relative_to(base) or "pending" in asset.relative_to(base).parts:
        raise ValueError("Asset must be moved out of pending into approved year folder")
    data=asset.read_bytes()
    if hashlib.sha256(data).hexdigest()!=m["sha256"]:
        raise ValueError("Image digest mismatch")
    return m,data,validate(data)
