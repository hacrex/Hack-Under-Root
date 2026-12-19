import json
from collections import Counter
from content_parser import catalog


def audit(root="."):
    return [dict(path=i["path"], title=i["title"], errors=i["errors"],
                 words=len(i["body"].split()), status=i["meta"].get("status", "unreviewed"))
            for i in catalog(root)]


if __name__ == "__main__":
    rows = audit()
    print(json.dumps({"total": len(rows), "eligible": sum(not r["errors"] for r in rows),
                      "blockers": Counter(e for r in rows for e in r["errors"]),
                      "articles": rows}, indent=2, default=str))
