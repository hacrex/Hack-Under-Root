import base64
from email.message import Message
import hashlib
from io import BytesIO
import json
from pathlib import Path
import sys
from unittest.mock import Mock

import httplib2
import pytest
import yaml
from PIL import Image
from google.auth.credentials import AnonymousCredentials
from googleapiclient.discovery import build

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import blogger_publish as publisher
import build_image_site
from content_parser import catalog
from duplicate_detector import existing
from github_ledger import GitHubLedger
from publication_ledger import Ledger


def review_fixture(item):
    from editorial_gate import CHECKS
    path = Path(item["path"])
    assert path == Path("2025/one.md")
    row = dict(path=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
               reviewer="fixture", checks=dict.fromkeys(CHECKS, True))
    Path("publishing/editorial-reviews.json").write_text(json.dumps({"article": row}))


def revise_fixture(item):
    Path(item["path"]).write_text("---\n" + yaml.safe_dump(item["meta"]) +
                                  "---\n# " + item["title"] + "\n\n" + item["body"])
    review_fixture(item)


@pytest.fixture
def article(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("BLOGGER_PUBLIC_HOST", raising=False)
    Path("2025").mkdir()
    meta = dict(id="article", status="approved", date="2025-04-09", date_verified=True,
                publish_at="2025-04-09T10:30:00+05:30")
    Path("2025/one.md").write_text("---\n" + yaml.safe_dump(meta) + "---\n# One\n\n## Results\n" + "word " * 120)
    out = BytesIO()
    Image.new("RGB", (1920, 1080)).save(out, "JPEG")
    data = out.getvalue()
    sha = hashlib.sha256(data).hexdigest()
    asset = Path(f"assets/images/2025/one/{sha}.jpg")
    asset.parent.mkdir(parents=True)
    asset.write_bytes(data)
    path = Path("publishing/images/article.yaml")
    path.parent.mkdir(parents=True)
    path.write_text(yaml.safe_dump(dict(local_path=str(asset), sha256=sha, creator="A & B",
        license="CC0", license_url="https://creativecommons.org/publicdomain/zero/1.0/",
        alt="Server", source_page="https://example.org/photo", review_status="approved",
        generated_status="authentic")))
    build_image_site.main()
    def open_image(req, timeout):
        prefix = "https://hacrex.github.io/Hack-Under-Root/"
        assert req.full_url == prefix + str(asset)
        response = BytesIO((Path("_image_site") / asset).read_bytes())
        response.headers = Message()
        response.headers["Content-Type"] = "image/jpeg"
        return response
    monkeypatch.setattr("hosted_image.urllib.request.build_opener", lambda *a: Mock(open=open_image))
    item = catalog()[0]
    review_fixture(item)
    return item


class Blogger:
    def __init__(self):
        self.post = None
        self.creates = 0
        self.fail_after_create = False
        self.status = "LIVE"

    def posts(self):
        return self

    def list(self, **kw):
        rows = [self.post] if self.post and self.post["status"] in kw["status"] else []
        return Mock(execute=lambda **k: dict(items=rows))

    def insert(self, blogId, isDraft, body):
        assert isDraft and "<figure>" in body["content"] and "<h2>Results" in body["content"]
        def send(num_retries):
            assert num_retries == 0
            self.creates += 1
            self.post = dict(body, id="99", status="DRAFT")
            if self.fail_after_create:
                raise TimeoutError
            return self.post
        return Mock(execute=send)

    def get(self, blogId, postId, view):
        assert postId == "99" and view == "ADMIN"
        return Mock(execute=lambda **k: self.post.copy())

    def patch(self, blogId, postId, body):
        def send(num_retries):
            assert num_retries == 0
            self.post.update(body)
            return self.post
        return Mock(execute=send)

    def publish(self, blogId, postId, publishDate):
        def send(num_retries):
            assert num_retries == 0
            self.post.update(status=self.status, published=publishDate, url="https://example.org/one")
            return self.post
        return Mock(execute=send)


@pytest.mark.parametrize("status", ["LIVE", "SCHEDULED"])
def test_pipeline_and_recovery(article, status):
    client = Blogger()
    client.fail_after_create = True
    ledger = Ledger("test.db")
    with pytest.raises(TimeoutError):
        publisher.run(client, "1", ledger, article, "draft")
    ledger.close()
    ledger = Ledger("test.db")
    def run(mode, confirmed=False):
        return publisher.run(client, "1", ledger, article, mode, confirmed)
    assert run("draft").startswith("skipped")
    assert run("sync") == "draft"
    assert run("update") == "unchanged"
    article["title"] = "Revised title"
    revise_fixture(article)
    with pytest.raises(ValueError, match="Update"):
        run("publish", True)
    assert run("update") == "draft"
    with pytest.raises(ValueError, match="confirmation"):
        run("publish")
    article["meta"]["date_verified"] = False
    revise_fixture(article)
    with pytest.raises(ValueError, match="Verify"):
        run("publish", True)
    article["meta"]["date_verified"] = True
    revise_fixture(article)
    client.status = status
    if status == "SCHEDULED":
        article["meta"].update(date="2025-12-31", publish_at="2025-12-31T23:00:00+05:30")
        revise_fixture(article)
    assert run("publish", True) == status.lower()
    assert client.post["published"] == article["meta"]["publish_at"]
    client.post["status"] = "LIVE"
    assert run("sync") == "live"
    assert client.creates == 1
    with pytest.raises(ValueError):
        run("update")
    ledger.close()


def test_refuse_changed_remote(article):
    client = Blogger()
    ledger = Ledger(":memory:")
    publisher.run(client, "1", ledger, article, "draft")
    client.post["content"] += "manual edit"
    with pytest.raises(ValueError, match="content changed"):
        publisher.run(client, "1", ledger, article, "publish", True)
    with pytest.raises(ValueError, match="another blog"):
        ledger.bind("2")


def test_google_client_request_values():
    # Real installed discovery schema, no network or credentials.
    client = build("blogger", "v3", credentials=AnonymousCredentials(), static_discovery=True)
    urls = []
    def handle(uri, *args, **kwargs):
        urls.append(uri)
        return httplib2.Response({"status": "200"}), b"{}"
    client._http.request = handle
    assert existing(client, "123") == []
    assert len(urls) == 3
    for status in ("LIVE", "DRAFT", "SCHEDULED"):
        assert any("status=" + status in url for url in urls)


def test_github_lease_failure_stops_before_insert(article, monkeypatch):
    monkeypatch.setenv("STATE_REPOSITORY", "owner/private-state")
    monkeypatch.setenv("STATE_TOKEN", "fake")
    http = Mock()
    state = json.dumps(dict(version=1, blog="1", posts=[])).encode()
    http.get.return_value.json.return_value = dict(sha="prior", content=base64.b64encode(state))
    http.put.return_value.raise_for_status.side_effect = RuntimeError("conflict")
    client = Blogger()
    ledger = GitHubLedger("1", http)
    with pytest.raises(RuntimeError, match="conflict"):
        publisher.run(client, "1", ledger, article, "draft")
    assert http.put.call_args.kwargs["json"]["sha"] == "prior"
    assert client.creates == 0


def test_test_blog_only(monkeypatch):
    monkeypatch.setenv("BLOGGER_TEST_HOST", "hackunderroot.blogspot.com")
    service = Mock()
    service.blogs.return_value.get.return_value.execute.return_value = dict(
        id="1296083713719575382", url="https://hackunderroot.blogspot.com/")
    with pytest.raises(ValueError):
        publisher.verify_test_blog(service, "1296083713719575382")


def test_github_restart_and_release_recovery(article, monkeypatch):
    monkeypatch.setenv("STATE_REPOSITORY", "owner/private-state")
    monkeypatch.setenv("STATE_TOKEN", "fake")
    http = Mock()
    state = json.dumps(dict(version=1, blog="1", posts=[])).encode()
    current = dict(sha="0", content=base64.b64encode(state))
    http.get.return_value.json.return_value = current
    def save(endpoint, json, **kwargs):
        assert json["sha"] == current["sha"]
        current.update(content=json["content"], sha=str(int(current["sha"]) + 1))
        response = Mock()
        response.json.return_value = {"content": current.copy()}
        return response
    http.put.side_effect = save
    service = Blogger()
    def run(mode):
        return publisher.run(service, "1", GitHubLedger("1", http), article, mode, True)
    assert run("draft") == "draft"
    assert run("draft").startswith("skipped")
    real_publish = publisher.publish_draft
    def lost_response(*args, **kwargs):
        real_publish(*args, **kwargs)
        raise TimeoutError
    monkeypatch.setattr(publisher, "publish_draft", lost_response)
    with pytest.raises(TimeoutError):
        run("publish")
    assert run("sync") == "live"
    assert service.creates == 1 and current["sha"] == "4"


def test_undated_review_is_limited_to_one_revision(article):
    from draft_review import reviewed_draft
    path = Path(article["path"])
    path.write_text("---\nid: article\nstatus: draft\n---\n# Test\n\n## Results\n" + "sample " * 120)
    item = catalog()[0]
    assert not reviewed_draft(item, "draft")
    pin = dict(path=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    Path("publishing/test-drafts.json").write_text(json.dumps({"article": pin}))
    client, ledger = Blogger(), Ledger(":memory:")
    assert reviewed_draft(item, "preview")
    with pytest.raises(ValueError, match="Editorial review"):
        publisher.run(client, "1", ledger, item, "draft")
    review_fixture(item)
    assert publisher.run(client, "1", ledger, item, "draft") == "draft"
    assert publisher.run(client, "1", ledger, item, "draft").startswith("skipped")
    assert publisher.run(client, "1", ledger, item, "sync") == "draft"
    assert "published" not in client.post
    for operation in ("publish", "update"):
        with pytest.raises(ValueError, match="lacks approval"):
            publisher.run(client, "1", ledger, item, operation, True)
    assert not reviewed_draft(dict(item, errors=item["errors"] + ["duplicate ID"]), "draft")
    path.write_text(path.read_text() + "changed")
    assert not reviewed_draft(catalog()[0], "draft")


def test_pinned_trial_article_is_never_publishable(monkeypatch):
    from draft_review import reviewed_draft
    monkeypatch.chdir(Path(__file__).resolve().parents[1])
    item = next(i for i in catalog() if i["meta"].get("id") == "hur-2026-local-ai-hardware-memory-planning")
    assert not reviewed_draft(item, "draft"), "Rewritten trial requires fresh approval"
    assert not reviewed_draft(item, "publish")
    assert "date" not in item["meta"]

@pytest.mark.parametrize("mode", ["draft", "update", "publish"])
def test_depth_required_before_blogger_write(article, mode):
    registry = Path("publishing/editorial-reviews.json")
    rows = json.loads(registry.read_text())
    rows["article"]["checks"]["depth"] = False
    registry.write_text(json.dumps(rows))
    service, ledger = Mock(), Mock()
    with pytest.raises(ValueError, match="Editorial review"):
        publisher.run(service, "1", ledger, article, mode, True)
    assert not service.mock_calls and not ledger.mock_calls


def test_in_memory_edit_cannot_reuse_disk_review(article):
    article["body"] += " unreviewed"
    with pytest.raises(ValueError, match="changed since"):
        publisher.run(Mock(), "1", Mock(), article, "draft")
