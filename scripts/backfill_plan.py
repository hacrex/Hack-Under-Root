import argparse
import json
from pathlib import Path
from content_parser import catalog

def plan(start,end):
    items=catalog()
    rows=[]
    for i in items:
        year=int(Path(i["path"]).parent.name)
        if not start<=year<=end: continue
        errors=list(i["errors"])
        rows.append({"path":i["path"],"year":year,"date":str(i["meta"].get("date","")),"title":i["title"],"blockers":errors})
    return sorted(rows,key=lambda r:(r["year"],r["date"],r["path"]))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,default=2013)
    p.add_argument("--end",type=int,default=2026)
    a=p.parse_args()
    if not 2013<=a.start<=a.end<=2026: p.error("Invalid archive range")
    print(json.dumps(plan(a.start,a.end),indent=2))
