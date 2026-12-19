"""Publish approved originals with their photo credits and licenses."""
from html import escape
from pathlib import Path
from urllib.parse import quote
import yaml

from image_html import credit
from image_manifest import load_approved


def main():
    out = Path("_image_site")
    out.mkdir(exist_ok=False)
    items = []
    for path in sorted(Path("publishing/images").glob("*.yaml")):
        manifest = yaml.safe_load(path.read_text(encoding="utf-8"))
        if manifest.get("review_status") != "approved":
            continue
        relative = Path(manifest["local_path"])
        year = int(relative.parts[2])
        m, data, info = load_approved(path, year)
        target = out / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        link = quote(relative.as_posix())
        items.append((year, f'<li><a class="photo" href="{link}">{escape(m["alt"])}</a>'
                      f'<small>{year} · {info["width"]} × {info["height"]} · {info["format"]}</small>'
                      f'<div>{credit(m)}</div></li>'))
    items.sort(key=lambda pair: -pair[0])
    html = """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Photo credits | Hack Under Root</title>
<style>
body{max-width:52rem;margin:3rem auto;padding:0 5%;font:1rem/1.6 system-ui;color:#e9e9ec;background:#101116}
h1{font-size:clamp(2rem,6vw,3.5rem);margin:.5rem 0}
ul{padding:0;list-style:none}li{padding:1.4rem 0;border-top:1px solid #424348;overflow-wrap:anywhere}
a{color:#c5dafa}a:hover{color:white}small{display:block;color:#c2c2c5;margin:.25rem 0}
.photo{color:#f3d397;font-size:1.2rem;font-weight:600}
</style>
<a href="https://hackunderroot.blogspot.com/">Hack Under Root</a>
<h1>Photo credits</h1><p>Select a photo title to open the full-resolution file.
Each photograph retains its own license.</p><ul>
"""
    (out / "index.html").write_text(html + "\n".join(s for _, s in items) + "</ul></html>\n",
                                    encoding="utf-8")


if __name__ == "__main__":
    main()
