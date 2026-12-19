"""Inspect a local reservation. Use blogger_publish --mode sync to repair it."""
import argparse
import json
from pathlib import Path

from blogger_client import connect
from blogger_publish import marker, verify_test_blog
from duplicate_detector import existing
from publication_ledger import Ledger


def reconcile(ledger, rows, aid, apply=False):
    entry = ledger.get(aid)
    hits = [r for r in rows if marker(aid) in r.get("labels", [])]
    result = {"article_id": aid, "ledger": entry, "remote_matches": hits, "action": "manual review"}
    if entry and entry["state"] == "reserved" and len(hits) == 1 and hits[0].get("status", "").lower() == "draft":
        result["action"] = "record existing draft"
        if apply:
            ledger.record_draft(aid, hits[0]["id"], hits[0].get("url"))
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("article_id")
    p.add_argument("--ledger", type=Path, required=True)
    args = p.parse_args()
    if not args.ledger.is_file():
        p.error("Existing ledger required")
    service, blog = connect()
    verify_test_blog(service, blog)
    ledger = Ledger(args.ledger)
    try:
        print(json.dumps(reconcile(ledger, existing(service, blog), args.article_id), indent=2))
    finally:
        ledger.close()
