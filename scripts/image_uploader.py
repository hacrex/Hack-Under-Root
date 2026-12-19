"""Resolve approved, committed assets to GitHub Pages URLs; no cloud storage."""
from pathlib import Path
from urllib.parse import quote
from image_manifest import load_approved

BASE = "https://hacrex.github.io/Hack-Under-Root/"

def upload(manifest_path, year):
    manifest, data, info = load_approved(manifest_path, year)
    path = Path(manifest["local_path"]).resolve().relative_to(Path.cwd().resolve())
    # Deployment and public URL verification are separate prerequisites.
    return BASE + quote(path.as_posix(), safe="/")
