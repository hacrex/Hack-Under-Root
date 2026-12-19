import argparse
import hashlib
import json
import re
from pathlib import Path
from collections import Counter
from content_parser import discover,parse
from markdown_renderer import render
from seo_optimizer import metadata

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--mode",choices=["dry-run","draft"],default="dry-run")
    p.add_argument("--limit",type=int,default=2)
    p.add_argument("--ledger")
    args=p.parse_args()
    if not 1<=args.limit<=10: p.error("Limit must be 1–10")
    items=[parse(path) for path in discover(".")]
    ids=Counter(str(i["meta"].get("id")) for i in items)
    eligible=[i for i in items if not i["errors"] and ids[str(i["meta"]["id"])]==1 and re.fullmatch(r"[A-Za-z0-9_-]{1,80}",str(i["meta"]["id"]))]
    eligible.sort(key=lambda i:str(i["meta"]["date"]))
    print(json.dumps({"scanned":len(items),"eligible":len(eligible),"selected":[i["path"] for i in eligible[:args.limit]]},indent=2))
    if args.mode=="dry-run":
        for item in eligible[:args.limit]: render(item["body"]); metadata(item)
        return
    if not args.ledger or not Path(args.ledger).is_absolute(): p.error("Draft mode requires an absolute durable ledger path")
    from blogger_client import connect
    from duplicate_detector import existing,matches
    from hosted_image import cover
    from publication_ledger import Ledger
    service,blog_id=connect()
    rows=existing(service,blog_id)
    ledger=Ledger(args.ledger)
    created=0
    try:
        for item in eligible:
            if created>=args.limit: break
            aid=str(item["meta"]["id"])
            marker="hur-"+hashlib.sha256(aid.encode()).hexdigest()[:24]
            seo=metadata(item)
            if ledger.get(aid) or matches(rows,seo["title"],marker):
                print("Skipped existing or reserved:",aid)
                continue
            manifest=Path("publishing/images")/(aid+".yaml")
            if not manifest.is_file():
                print("Skipped missing approved image:",aid)
                continue
            html=cover(manifest,int(Path(item["path"]).parent.name))+render(item["body"])
            from internal_links import related,render_links
            from urllib.parse import urlsplit
            import os
            host=os.environ.get("BLOGGER_PUBLIC_HOST","")
            if host:
                catalog=[{"id":r["id"],"title":r.get("title",""),"url":r.get("url",""),"state":"published"} for r in rows if r.get("status","").lower()=="live"]
                html+=render_links(related(item,catalog,host))
            digest=hashlib.sha256(html.encode()).hexdigest()
            if not ledger.reserve(aid,digest): continue
            # Never retry an ambiguous remote create automatically.
            result=service.posts().insert(blogId=blog_id,isDraft=True,body={"title":seo["title"],"content":html,"labels":seo["labels"]+[marker]}).execute(num_retries=0)
            ledger.record_draft(aid,result["id"],result.get("url"))
            rows.append({"id":result["id"],"title":seo["title"],"labels":[marker]})
            created+=1
            print("Created draft:",aid,result["id"])
    finally:
        ledger.close()

if __name__=="__main__":
    main()
