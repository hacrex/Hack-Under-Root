"""Normalize Openverse records to the same review format as Commons."""
import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from image_discovery import AGENT, LICENSES


def search(query):
    url = "https://api.openverse.org/v1/images/?" + urlencode({
        "q": query, "license_type": "commercial", "page_size": 20, "size": "large", "aspect_ratio": "wide", "source": "wikimedia"})
    with urlopen(Request(url, headers={"User-Agent": AGENT}), timeout=25) as r:
        results = json.loads(r.read(4 * 1024 * 1024)).get("results", [])
    rows = []
    for x in results:
        code = x.get("license")
        name = {"cc0": "CC0", "pdm": "Public domain"}.get(code)
        if code in ("by", "by-sa"):
            name = f"CC {code.upper()} {x.get('license_version')}"
        width, height = x.get("width") or 0, x.get("height") or 0
        if name not in LICENSES or width < 1280 or height < 720 or not x.get("url"):
            continue
        rows.append(dict(provider="openverse", title=x.get("title") or query,
                         url=x["url"], source_page=x.get("foreign_landing_url"),
                         creator=x.get("creator"), license=name, license_url=x.get("license_url"),
                         width=width, height=height, source_date=None,
                         review_status="pending", generated_status="unknown"))
    return rows
