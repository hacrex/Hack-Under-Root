"""Manual candidate discovery; downloads remain quarantined until editorial approval."""
import argparse
import json
from pathlib import Path
from content_parser import parse
from image_discovery import search
from image_ranking import rank
from image_downloader import download

def main():
    p = argparse.ArgumentParser()
    p.add_argument("article")
    p.add_argument("--download",action="store_true")
    args = p.parse_args()
    path = Path(args.article)
    if len(path.parts)!=2 or not path.parent.name.isdigit() or path.suffix!=".md": p.error("Use YEAR/article.md")
    year = int(path.parent.name)
    if year<2013 or path.stem.lower()=="readme": p.error("Invalid article")
    article = parse(path)
    if not article["title"]: p.error("Missing article title")
    candidates = rank(search(article["title"]), article["title"])
    folder = Path("assets/images") / str(year) / path.stem / "pending"
    if args.download:
        folder.mkdir(parents=True,exist_ok=True)
        for candidate in candidates[:3]:
            try:
                candidate.update(download(candidate["url"],folder))
            except (ValueError,OSError) as exc:
                candidate["download_error"] = str(exc)
        (folder/"candidates.json").write_text(json.dumps(candidates,indent=2),encoding="utf-8")
    print(json.dumps(candidates,indent=2))

if __name__=="__main__":
    main()
