"""A write requires a selected article, a verified test blog and durable state."""
import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
from urllib.parse import urlsplit

from blogger_client import connect
from content_parser import catalog, parse, publication_time
from draft_review import reviewed_draft
from editorial_gate import require_review
from duplicate_detector import existing, matches
from github_ledger import GitHubLedger
from hosted_image import cover
from internal_links import related, render_links
from markdown_renderer import render
from post_operations import publish_draft, update_draft
from publication_ledger import Ledger
from seo_optimizer import metadata


def marker(aid):
    return "hur-" + hashlib.sha256(aid.encode()).hexdigest()[:24]


def digest(post):
    fields = [post["title"], post["content"], sorted(post.get("labels", []))]
    return hashlib.sha256(json.dumps(fields, ensure_ascii=False).encode()).hexdigest()


def payload(item, rows):
    aid = item["meta"]["id"]
    seo = metadata(item)
    manifest = Path("publishing/images") / (aid + ".yaml")
    html = cover(manifest, int(Path(item["path"]).parent.name)) + render(item["body"])
    host = os.getenv("BLOGGER_PUBLIC_HOST")
    if host:
        links = [dict(id=r["id"], title=r.get("title", ""), url=r.get("url", ""), state="published")
                 for r in rows if r.get("status", "").upper() == "LIVE"]
        html += render_links(related(item, links, host))
    return dict(title=seo["title"], content=html, labels=seo["labels"] + [marker(aid)])


def read_owned(service, blog, pid, tag):
    row = service.posts().get(blogId=blog, postId=pid, view="ADMIN").execute(num_retries=3)
    if row["id"] != pid or tag not in row.get("labels", []):
        raise ValueError("Remote ownership mismatch")
    return row


def reconcile(ledger, aid, remote):
    entry = ledger.get(aid)
    state = entry["state"]
    status = remote["status"].lower()
    if entry["post_id"] and entry["post_id"] != remote["id"]:
        raise ValueError("Remote ID changed")
    if marker(aid) not in remote.get("labels", []) or digest(remote) != entry["digest"]:
        raise ValueError("Remote content changed. Review the draft manually")
    if status == "draft" and state in ("reserved", "updating", "draft"):
        if state != "draft":
            ledger.transition(aid, state, "draft", post_id=remote["id"], url=remote.get("url"))
        return "draft"
    if status in ("live", "scheduled") and state in ("releasing", "scheduled", "live"):
        if datetime.fromisoformat(remote["published"]) != datetime.fromisoformat(entry["target"]):
            raise ValueError("Blogger did not preserve the requested timestamp")
        if status == "live" and urlsplit(remote.get("url", "")).scheme != "https":
            raise ValueError("Expected HTTPS public URL")
        if state != status:
            ledger.transition(aid, state, status, url=remote.get("url"))
        return status
    raise ValueError("Ambiguous remote state. Inspect Blogger before retrying")


def run(service, blog, ledger, item, mode, confirmed=False):
    aid = item["meta"]["id"]
    if item.get("errors") and not reviewed_draft(item, mode):
        raise ValueError("Article lacks approval for this operation")
    if mode in ("draft", "update", "publish"):
        require_review(item)
        current = parse(Path(item["path"]))
        if any(item.get(k) != current[k] for k in ("title", "body", "meta")):
            raise ValueError("Article changed since editorial review")
    tag = marker(aid)
    ledger.bind(blog)
    rows = existing(service, blog)
    entry = ledger.get(aid)
    hits = matches(rows, metadata(item)["title"], tag)
    if mode == "draft":
        if entry or hits:
            return "skipped existing or reserved"
        body = payload(item, rows)
        if not ledger.reserve(aid, digest(body)):
            return "already reserved"
        result = service.posts().insert(blogId=blog, isDraft=True, body=body).execute(num_retries=0)
        return reconcile(ledger, aid, read_owned(service, blog, result["id"], tag))

    if not entry or len(hits) != 1 or tag not in hits[0].get("labels", []):
        raise ValueError("Expected one owned post and no title conflicts")
    remote = read_owned(service, blog, hits[0]["id"], tag)
    if mode == "sync":
        return reconcile(ledger, aid, remote)
    if entry["state"] != "draft" or reconcile(ledger, aid, remote) != "draft":
        raise ValueError("Only a verified draft may be changed")
    body = payload(item, rows)
    pid = remote["id"]
    if mode == "update":
        if digest(body) == entry["digest"]:
            return "unchanged"
        ledger.transition(aid, "draft", "updating", digest=digest(body))
        update_draft(service, blog, pid, tag, **body)
    elif mode == "publish" and confirmed:
        if digest(body) != entry["digest"]:
            raise ValueError("Update and review the changed draft first")
        stamp = publication_time(item).isoformat()
        ledger.transition(aid, "draft", "releasing", target=stamp)
        publish_draft(service, blog, pid, tag, stamp, confirmed=True)
    else:
        raise ValueError("Explicit release confirmation required")
    return reconcile(ledger, aid, read_owned(service, blog, pid, tag))


def verify_test_blog(service, blog):
    host = os.environ["BLOGGER_TEST_HOST"].lower()
    info = service.blogs().get(blogId=blog).execute(num_retries=2)
    if (blog == "1296083713719575382" or info["id"] != blog or
            urlsplit(info["url"]).hostname != host or not host.endswith(".blogspot.com")
            or host == "hackunderroot.blogspot.com"):
        raise ValueError("A separate Blogger test blog is required")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["dry-run", "preview", "draft", "sync", "update", "publish"], default="dry-run")
    p.add_argument("--limit", type=int, default=2)
    p.add_argument("--article-id")
    p.add_argument("--confirm-release", action="store_true")
    store = p.add_mutually_exclusive_group()
    store.add_argument("--ledger", type=Path)
    store.add_argument("--github-ledger", action="store_true")
    args = p.parse_args()
    if not 1 <= args.limit <= 10:
        p.error("Limit must be 1–10")
    items = catalog()
    eligible = sorted((i for i in items if not i["errors"]),
                      key=lambda i: (str(i["meta"]["date"]), i["meta"]["id"]))
    selected = [i for i in eligible if not args.article_id or i["meta"]["id"] == args.article_id]
    if args.article_id and not selected:
        selected = [i for i in items if i["meta"].get("id") == args.article_id
                    and reviewed_draft(i, args.mode)]
    print(json.dumps(dict(scanned=len(items), eligible=len(eligible),
                          selected=[i["path"] for i in selected[:args.limit]]), indent=2))
    if args.mode == "dry-run":
        for item in selected[:args.limit]:
            render(item["body"])
            metadata(item)
        return
    if not args.article_id or len(selected) != 1:
        p.error("Select one approved article by its unique --article-id")
    if args.mode == "preview":
        body = payload(selected[0], [])
        print(json.dumps({"title": body["title"], "html_bytes": len(body["content"].encode()),
                          "verified_cover": True, "payload_digest": digest(body)}, indent=2))
        return
    if not args.github_ledger and (not args.ledger or not args.ledger.is_absolute()):
        p.error("Provide an absolute persistent --ledger or --github-ledger")
    if args.mode == "publish" and not args.confirm_release:
        p.error("Publishing requires --confirm-release")
    required = ["BLOGGER_TEST_HOST", "BLOGGER_BLOG_ID", "BLOGGER_CLIENT_ID",
                "BLOGGER_CLIENT_SECRET", "BLOGGER_REFRESH_TOKEN"]
    if args.github_ledger:
        required.extend(["STATE_TOKEN", "STATE_REPOSITORY"])
    missing = [key for key in required if not os.environ.get(key)]
    if missing:
        p.error("Missing configuration: " + ", ".join(missing))
    if args.mode in ('draft', 'update', 'publish'):
        require_review(selected[0])
    service, blog = connect()
    verify_test_blog(service, blog)
    ledger = GitHubLedger(blog) if args.github_ledger else Ledger(args.ledger)
    try:
        print(run(service, blog, ledger, selected[0], args.mode, args.confirm_release))
    finally:
        ledger.close()


if __name__ == "__main__":
    main()
