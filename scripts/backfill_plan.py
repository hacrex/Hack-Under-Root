import argparse
import json
from collections import Counter
from pathlib import Path
from content_parser import discover,parse

def plan(start,end):
    items=[parse(p) for p in discover(".")]
    counts=Counter(str(i["meta"].get("id")) for i in items)
    rows=[]
    for i in items:
        year=int(Path(i["path"]).parent.name)
        if not start<=year<=end: continue
        errors=list(i["errors"])
        aid=str(i["meta"].get("id",""))
        if aid and counts[aid]>1: errors.append("duplicate ID")
        rows.append({"path":i["path"],"year":year,"date":str(i["meta"].get("date","")),"title":i["title"],"blockers":errors})
    return sorted(rows,key=lambda r:(r["year"],r["date"],r["path"]))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,default=2013)
    p.add_argument("--end",type=int,default=2026)
    a=p.parse_args()
    if not 2013<=a.start<=a.end<=2026: p.error("Invalid archive range")
    print(json.dumps(plan(a.start,a.end),indent=2))
