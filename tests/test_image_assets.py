import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from image_ranking import rank
from publication_ledger import Ledger
from image_html import figure
import pytest

def test_rank():
    rows=[{"title":"Unrelated","width":1280,"height":720},{"title":"Ollama local AI","width":1920,"height":1080}]
    assert rank(rows,"Ollama local AI")[0]==rows[1]

def test_ledger(tmp_path):
    l=Ledger(tmp_path/"ledger.db")
    assert l.reserve("one","hash")
    assert not l.reserve("one","hash")
    l.record_draft("one","remote")
    assert l.get("one")["post_id"]=="remote"
    l.close()

def test_unapproved_html():
    with pytest.raises(ValueError): figure({}, {}, "https://example.com/image.png")
