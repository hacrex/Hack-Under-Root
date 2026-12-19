"""Research covers. Every download remains pending until editorial review."""
import argparse
import json
import re
import sys
from pathlib import Path

import image_discovery
import openverse_discovery
from content_parser import discover, parse
from image_downloader import allowed, download
from image_ranking import rank


def research(query, provider="both"):
    providers = {"commons": image_discovery, "openverse": openverse_discovery}
    candidates, failures = {}, []
    for key, source in providers.items():
        if provider not in ("both", key):
            continue
        try:
            for row in source.search(query):
                url = row["url"].split("?")[0] if allowed(row["url"]) else row["url"]
                candidates.setdefault(url, {**row, "url": url, "provider": key})
        except (OSError, ValueError) as exc:
            failures.append(key)
            print(f"{key} unavailable ({type(exc).__name__})", file=sys.stderr)
    if not candidates and failures:
        raise RuntimeError("No results and at least one provider unavailable")
    return rank(list(candidates.values()), query)


def collect(path, rows, year, limit=3):
    folder = Path("assets/images") / str(year) / path.stem / "pending"
    folder.mkdir(parents=True, exist_ok=True)
    count = 0
    for row in rows:
        if count == limit:
            break
        if not allowed(row["url"]):
            continue
        if year <= 2024:
            # Require positive evidence of an earlier source, including for Openverse.
            match = re.search(r"\b(19\d{2}|20\d{2})\b", str(row.get("source_date")))
            if not match or int(match[0]) > year or re.search(
                    r"ai[- ]generated|midjourney|stable diffusion|dall-e", row["title"], re.I):
                continue
        try:
            info = download(row["url"], folder)
            if row.get("sha256") and info["sha256"] != row["sha256"]:
                raise ValueError("Source digest changed")
            row.update(info)
            count += 1
        except (ValueError, OSError) as exc:
            row["download_error"] = str(exc)
    (folder / "candidates.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    return count


def main():
    p = argparse.ArgumentParser()
    p.add_argument("article", type=Path)
    p.add_argument("--download", action="store_true")
    p.add_argument("--provider", choices=["commons", "openverse", "both"], default="both")
    group = p.add_mutually_exclusive_group()
    group.add_argument("--query", help="Specific subject to find, e.g. graphics card")
    group.add_argument("--pinned", action="store_true", help="Use the reviewed list of candidate URLs")
    args = p.parse_args()
    path = args.article
    if path not in discover(".") or path.is_symlink() or path.parent.is_symlink() or path.stem in (".", ".."):
        p.error("Use an archive article path YEAR/article.md")
    year = int(path.parent.name)
    if args.pinned:
        pins = json.loads(Path("publishing/candidates.json").read_text(encoding="utf-8"))
        rows = pins.get(path.as_posix(), [])
        if not rows:
            p.error("No pinned source for article")
    else:
        query = args.query or parse(path)["title"]
        if not query:
            p.error("Missing query")
        rows = research(query, args.provider)
    count = collect(path, rows, year) if args.download else None
    print(json.dumps(rows, indent=2))
    if count == 0:
        raise SystemExit("No acceptable downloads. Check the query and source evidence.")


if __name__ == "__main__":
    main()
