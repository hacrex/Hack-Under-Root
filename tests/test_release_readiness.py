import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from theme_audit import audit
from post_operations import publish_draft
import pytest

def test_theme(tmp_path):
    p=tmp_path/"theme.xml"
    p.write_text("<html/>")
    assert audit(p)["checks"]["xml_valid"]

def test_publish_confirmation():
    with pytest.raises(ValueError): publish_draft(None,"blog","post","marker","2020-01-01T00:00:00+00:00")

def test_actual_glass_theme():
    theme = Path(__file__).resolve().parents[1] / "Blogger theme/HackUnderRoot-Glass.xml"
    assert all(audit(theme)["checks"].values())
