import argparse
import hashlib
import json
from pathlib import Path
from blogger_client import connect
from duplicate_detector import existing
from publication_ledger import Ledger

def reconcile(ledger,rows,aid,apply=False):
    entry=ledger.get(aid)
    marker="hur-"+hashlib.sha256(aid.encode()).hexdigest()[:24]
    hits=[r for r in rows if marker in r.get("labels",[])]
    result={"article_id":aid,"ledger":entry,"remote_matches":hits,"action":"manual review"}
    if entry and entry["state"]=="reserved" and len(hits)==1 and hits[0].get("status","").lower()=="draft":
        result["action"]="record existing draft"
        if apply: ledger.record_draft(aid,hits[0]["id"],hits[0].get("url"))
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("article_id")
    p.add_argument("--ledger",required=True)
    p.add_argument("--apply",action="store_true")
    a=p.parse_args()
    if not Path(a.ledger).is_file(): p.error("Existing ledger required")
    service,blog=connect()
    ledger=Ledger(a.ledger)
    try: print(json.dumps(reconcile(ledger,existing(service,blog),a.article_id,a.apply),indent=2))
    finally: ledger.close()
