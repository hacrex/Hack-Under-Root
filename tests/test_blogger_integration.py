import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from duplicate_detector import matches
from seo_optimizer import metadata

def test_duplicates():
    rows=[{"title":"Local AI","labels":["hur-abc"]}]
    assert matches(rows," local  AI ","other")
    assert matches(rows,"Changed title","hur-abc")
    assert not matches(rows,"Other","other")

def test_seo():
    m=metadata({"title":"Example","body":"word "*100,"meta":{"category":"AI"}})
    assert len(m["description"])<=160
    assert m["labels"]==["AI"]
