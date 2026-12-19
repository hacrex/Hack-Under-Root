"""Parse Blogger XML and inspect actual elements separately from script hints."""
import json
from pathlib import Path
import xml.etree.ElementTree as ET


def audit(path):
    raw = path.read_text(encoding="utf-8")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        return {"path": str(path), "checks": {"xml_valid": False}, "error": str(exc)}
    def has(tag, attribute, value):
        return any(node.get(attribute) == value for node in root.iter() if node.tag.split("}")[-1] == tag)
    checks = dict(
        xml_valid=True,
        canonical=has("link", "rel", "canonical"),
        viewport=has("meta", "name", "viewport"),
        description=has("meta", "name", "description"),
        open_graph=has("meta", "property", "og:title"),
        structured_data=has("script", "type", "application/ld+json"),
        mobile_rules="@media(max-width:" in raw,
        reduced_motion="prefers-reduced-motion" in raw,
        responsive_images="max-width:100%" in raw and "height:auto" in raw,
    )
    return dict(path=str(path), checks=checks, bytes=path.stat().st_size,
                script_hints=dict(analytics="gtag" in raw, adsense="adsbygoogle" in raw))


if __name__ == "__main__":
    rows = [audit(path) for path in sorted(Path("Blogger theme").glob("*.xml"))]
    print(json.dumps(rows, indent=2))
    if not rows or not all(r["checks"]["xml_valid"] for r in rows):
        raise SystemExit(1)
    if not any(r["path"].endswith("HackUnderRoot-Glass.xml") and all(r["checks"].values()) for r in rows):
        raise SystemExit(1)
