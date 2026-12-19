import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from internal_links import related,render_links
from publication_ledger import Ledger
from reconcile_publication import reconcile
import hashlib

def test_links():
    article={"title":"Local AI inference","meta":{"id":"a"}}
    rows=[{"id":"b","title":"Local AI","state":"published","url":"https://example.com/b"},{"id":"c","title":"Local AI","state":"draft","url":"https://example.com/c"}]
    assert len(related(article,rows,"example.com"))==1
    assert "example.com/b" in render_links(related(article,rows,"example.com"))

def test_reconcile(tmp_path):
    ledger=Ledger(tmp_path/"ledger.db")
    ledger.reserve("a","digest")
    marker="hur-"+hashlib.sha256(b"a").hexdigest()[:24]
    rows=[{"id":"remote","status":"DRAFT","labels":[marker]}]
    reconcile(ledger,rows,"a",True)
    assert ledger.get("a")["post_id"]=="remote"
    ledger.close()
