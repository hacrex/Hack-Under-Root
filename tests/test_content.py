import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from content_parser import parse
from markdown_renderer import render

def test_draft_blocked(tmp_path):
    folder = tmp_path / "2024"
    folder.mkdir()
    p = folder / "test.md"
    p.write_text("# Example\n\n**Date:** 2024\n\nDraft")
    assert "not approved" in parse(p)["errors"]

def test_render():
    assert "<h2>" in render("## Example")
    assert "javascript:" not in render("[bad](javascript:alert(1))")
