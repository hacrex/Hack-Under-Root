import json
from pathlib import Path
import sys
from unittest.mock import Mock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from content_parser import catalog, parse
import image_pipeline
from image_manifest import load_approved
from image_downloader import allowed
from seo_optimizer import metadata


def test_archive_contract(tmp_path):
    year = tmp_path / "2024"
    year.mkdir()
    text = """---
title: "a---b"
id: fixed
status: approved
date: 2024-10-01
---
"""
    (year / "a.md").write_text(text + "word " * 120)
    (year / "b.md").write_text(text + "word " * 100 + "Generated for the Hack Under Root Archive.")
    (year / "c.md").write_text("---\nid: [\n---\n")
    a, b, c = catalog(tmp_path)
    assert a["title"] == "a---b" and "duplicate ID" in a["errors"]
    assert "archive placeholder" in b["errors"]
    assert "parse failure" in c["errors"][0]


def test_published_never_reinserted(tmp_path):
    path = tmp_path / "2014" / "old.md"
    path.parent.mkdir()
    path.write_text("---\nstatus: approved\nblogger_post_id: '123'\n---\n# An old article")
    assert "already on Blogger" in parse(path)["errors"]


def test_reserved_labels():
    with pytest.raises(ValueError):
        metadata(dict(meta=dict(tags=["hur-other"]), title="article", body="body"))


def test_pinned_photos():
    pins = json.loads(Path("publishing/candidates.json").read_text())
    for article, rows in pins.items():
        assert Path(article).is_file()
        for row in rows:
            assert allowed(row["url"])
            assert row["review_status"] == "pending"
            assert row["width"] >= 1920 and row["height"] >= 1080
            assert row["creator"] and row["license_url"].startswith("https://")
            assert len(row["sha256"]) == 64
            if int(article[:4]) <= 2024:
                assert int(row["source_date"][:4]) <= int(article[:4])


def test_combined_discovery(monkeypatch):
    url = "https://upload.wikimedia.org/same.jpg"
    row = dict(width=2000, height=1200, title="mountain", url=url)
    monkeypatch.setattr(image_pipeline.image_discovery, "search", lambda q: [row])
    monkeypatch.setattr(image_pipeline.openverse_discovery, "search", lambda q: [row, dict(row, url=url+"2")])
    results = image_pipeline.research("mountain")
    assert [r["provider"] for r in results] == ["commons", "openverse"]


def test_skip_missing_provenance(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    download = Mock()
    monkeypatch.setattr(image_pipeline, "download", download)
    rows = [dict(url="https://upload.wikimedia.org/file.png", title="Example", source_date=d)
            for d in (None, "2025-01-01")]
    assert image_pipeline.collect(Path("2024/article.md"), rows, 2024) == 0
    download.assert_not_called()


@pytest.mark.parametrize("name", ["pending/image.png", "../image.png", "slug/image.png"])
def test_reject_unreviewed_asset_path(tmp_path, name):
    manifest = tmp_path / "x.yaml"
    manifest.write_text(json.dumps(dict(review_status="approved", generated_status="authentic",
        source_page="https://example.com", creator="A", license="CC0", license_url="https://example.com",
        sha256="0"*64, alt="test", local_path="assets/images/2025/" + name)))
    with pytest.raises(ValueError, match="Expected"):
        load_approved(manifest, 2025, tmp_path)


def test_staging_requires_historical_review(tmp_path, monkeypatch):
    import prepare_cover
    monkeypatch.chdir(tmp_path)
    Path("2014").mkdir()
    Path("2014/example.md").write_text("---\nid: example\n---\n# Example")
    with pytest.raises(ValueError, match="Historical"):
        prepare_cover.stage("2014/example.md")


def test_credit_links_and_escaping():
    from image_html import credit
    manifest = dict(review_status="approved", title="A & B", creator="C <D>",
                    creator_url="https://example.org/author", source_page="https://example.org/photo",
                    license="CC0", license_url="https://example.org/license")
    html = credit(manifest)
    assert 'href="https://example.org/author">C &lt;D&gt;' in html
    assert "A &amp; B" in html
    with pytest.raises(ValueError):
        credit(dict(manifest, creator_url="javascript:void(0)"))
