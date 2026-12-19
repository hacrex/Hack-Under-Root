# Test a Markdown article on Blogger

Run from the project root with Python 3.12. The commands below also work in a cloud workspace. Production writes are disabled. The daily workflow runs a read-only check at 09:00 IST.

## Check the archive

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python -m pytest tests/
python scripts/content_audit.py
python scripts/backfill_plan.py --start 2013 --end 2026
python scripts/theme_audit.py
python scripts/blogger_publish.py --mode dry-run
```

The preview checks article eligibility. It does not verify image availability. Archive templates, entries with existing Blogger IDs, duplicate IDs, drafts and articles with unverified or incomplete dates are excluded. Check the backfill report before assigning dates. Preserve the original offset in timestamps. The public [Blogger feed](https://hackunderroot.blogspot.com/feeds/posts/default?alt=json&max-results=100) supplies the 13 existing post IDs and publication timestamps. A URL path or sitemap modification date can differ from publication.

## Prepare one reviewed article

Use one Markdown file per article in its four-digit year directory. Keep its stable ID across file moves. Use the following skeleton for a disposable test article. Replace the placeholders only with confirmed values. Use an approved new release date for new work. Keep unverified archive labels separate.

```yaml
---
id: test-local-ai
status: draft
date: "YYYY-MM-DD"
publish_at: "YYYY-MM-DDTHH:MM:SS+05:30"
date_verified: false
category: Artificial Intelligence
labels: [Local AI, Inference]
---
```

Add one H1 and at least 100 words of reviewed content. Set `status` to `approved` after editorial review. Set `date_verified` to true only after checking the source timestamp or approving the new release time. The timestamp must include a UTC offset, and its date must match the archive year and date. A historical post without a verified date stays on hold. Prepare its [approved cover](IMAGE_PIPELINE.md) and verify [GitHub Pages](IMAGE_HOSTING.md).

## Connect a separate test blog

1. Create a disposable Blogger test blog. Enable Blogger API v3, configure OAuth consent and a Desktop client. Store the client JSON outside this repository.
2. Run `python scripts/oauth_setup.py --client-json /private/client.json --output /private/blogger-token.json` on a machine where you control the browser and loopback callback. Complete consent personally. Keep both files private.
3. Set the four BLOGGER secrets listed in `.env.example` through your secret manager. Set BLOGGER_TEST_HOST to the exact test hostname without a protocol. The CLI checks the blog ID and hostname against Blogger and rejects the production blog.
4. Choose one state store per test blog. Never alternate between independent stores. Back up SQLite with `ledger_snapshot.snapshot` before maintenance. Use the GitHub option below on ephemeral runners.

## Exercise the test pipeline

```bash
python scripts/blogger_publish.py --mode draft --article-id test-local-ai --ledger /private/test.db
python scripts/blogger_publish.py --mode sync --article-id test-local-ai --ledger /private/test.db
python scripts/blogger_publish.py --mode update --article-id test-local-ai --ledger /private/test.db
```

Inspect the rendered draft and image credits. Repeat draft creation and check for a skip. Edit the Markdown, review it again and run update. An unchanged article is skipped. Manual remote changes block updates. After separate permission to release the test post, run the following once.

```bash
python scripts/blogger_publish.py --mode publish --article-id test-local-ai --ledger /private/test.db --confirm-release
```

Blogger receives the verified timestamp through [posts.publish](https://developers.google.com/blogger/docs/3.0/reference/posts/publish). Check whether Blogger preserved it, including for a backfill or a future schedule. Run sync after the scheduled time. Review the public URL, title, content, timestamp and image. Publishing a test post can make it visible to the test blog's audience.

## Durable state in GitHub

Use a private state repository. On its `blogger-state` branch initialize `ledger-BLOG_ID.json` once, substituting the numeric test blog ID in the filename and string below.

```json
{"version":1,"blog":"BLOG_ID","posts":[]}
```

Grant a fine-grained STATE_TOKEN contents read/write access only to the private state repository. Configure STATE_REPOSITORY as owner/repository. Replace `--ledger /private/test.db` with `--github-ledger` on every command. For Actions, protect the blogger-test environment with trusted reviewers and main-only access. Use the five secrets and two variables in blogger-test.yml. Dispatch **Blogger test blog** from main for a single article. The confirmation checkbox is needed for publish only.

A checkpoint uses the previous blob SHA. A missing state file, conflicting writer or failed checkpoint stops the job. Never reset the file to retry. If an insert, update or release timed out, run sync first. It checks ownership, unique matching, post ID and exact payload before recording recovery. A mismatch, an absent marker, multiple candidates, a changed timestamp or a request that never arrived needs manual review. Exact comparisons can also flag Blogger's own HTML normalization. Retain the reservation while investigating. The CLI never automatically retries writes or edits live posts.

## Unpublished trial with the approved local AI article

The article **Planning Hardware for Local LLMs** has separate approval for a draft on the test blog. Its original file stays undated. The registry at `publishing/test-drafts.json` binds the permission to the article ID, file path and exact Markdown digest. Editing the article invalidates this permission. Never refresh the digest without a new review.

Run this read-only check from the repository root. It fetches the approved image from Pages, verifies the MIME type and digest, and renders the full Blogger payload without OAuth or a remote write.

```bash
article=hur-2026-local-ai-hardware-memory-planning
python scripts/blogger_publish.py --mode preview --article-id "$article"
```

With the test blog, OAuth and one persistent state store configured, run the following or select the same operations in the **Blogger test blog** workflow.

```bash
python scripts/blogger_publish.py --mode draft --article-id "$article" --github-ledger
python scripts/blogger_publish.py --mode draft --article-id "$article" --github-ledger
python scripts/blogger_publish.py --mode sync --article-id "$article" --github-ledger
```

The second draft operation must skip the existing reservation. Sync must report draft. Inspect the test blog for exactly one unpublished post. This permission cannot update, schedule, backdate or publish the article. The archive audit continues to exclude it from release eligibility.
