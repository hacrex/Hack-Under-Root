import json
from content_parser import discover, parse

def audit(root="."):
    rows = []
    for path in discover(root):
        try:
            item = parse(path)
            rows.append({k: item[k] for k in ("path", "title", "errors")})
        except (ValueError, OSError) as exc:
            rows.append({"path": str(path), "errors": [str(exc)]})
    return rows

if __name__ == "__main__":
    rows = audit()
    print(json.dumps({"total": len(rows), "eligible": sum(not r["errors"] for r in rows), "articles": rows}, indent=2))
