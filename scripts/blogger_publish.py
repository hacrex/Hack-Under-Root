import argparse
import json
from collections import Counter
from content_parser import discover, parse
from markdown_renderer import render

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["dry-run", "draft", "publish"], default="dry-run")
    parser.add_argument("--limit", type=int, default=2)
    args = parser.parse_args()
    items = [parse(p) for p in discover(".")]
    ids = Counter(str(i["meta"].get("id")) for i in items)
    eligible = [i for i in items if not i["errors"] and ids[str(i["meta"]["id"])] == 1]
    eligible.sort(key=lambda i: str(i["meta"]["date"]))
    print(json.dumps({"scanned":len(items),"eligible":len(eligible),"selected":[i["path"] for i in eligible[:max(0,args.limit)]]}, indent=2))
    if args.mode != "dry-run":
        raise SystemExit("Live publishing locked: durable ledger, image review and remote reconciliation must be implemented first.")
    for item in eligible[:max(0,args.limit)]:
        render(item["body"])

if __name__ == "__main__":
    main()
