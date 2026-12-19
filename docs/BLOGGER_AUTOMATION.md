# Automated Markdown Publishing to Blogger

Target blog: https://hackunderroot.blogspot.in/

## 1. Architecture

GitHub year folders → GitHub Actions → Python content validator → Markdown-to-HTML renderer → Blogger API v3 → publication ledger.

GitHub remains the source of truth. Blogger remains the public website. This guide specifies the implementation; it does not install a working publisher.

## 2. Content contract

Discover Markdown files under four-digit year directories only. Ignore README files and documentation. Support legacy title/date/category headers as well as YAML front matter. Normalize to the following format:

```yaml
---
id: hur-2026-local-ai-example
title: Running Local AI
date: "2026-12-19"
category: Artificial Intelligence
tags: [Local AI, Linux]
description: A practical guide to local inference.
status: approved
---
```

The date above is an illustrative value, not a historical publication claim. Require a verified historical date for backfill or explicitly approved new publication date. Archive-year-only dates and draft statuses must block publication. Require meaningful article text, unique IDs, valid links and reviewed image rights. Do not invent historical dates or silently rewrite old articles.

## 3. Google Cloud and OAuth setup

1. Create a Google Cloud project and enable Blogger API v3.
2. Configure the OAuth consent screen and add the blog owner's account as a test user if applicable.
3. Create a Desktop OAuth client for initial interactive authorization.
4. On a trusted local computer, install google-auth-oauthlib and google-api-python-client. Authorize the account with scope https://www.googleapis.com/auth/blogger using InstalledAppFlow.run_local_server, requesting offline access and consent. Obtain a refresh token from the returned credentials. Never commit the downloaded client configuration or token.
5. Use blogs.listByUser with userId= self to identify the correct blog ID; verify its URL before proceeding.
6. Add BLOGGER_CLIENT_ID, BLOGGER_CLIENT_SECRET, BLOGGER_REFRESH_TOKEN and BLOGGER_BLOG_ID as GitHub Actions environment secrets. Restrict the publishing environment to trusted branches and reviewers.
7. Test token refresh before enabling schedules. External OAuth apps in Testing may have refresh tokens that expire after seven days; review Google's publishing and verification requirements for durable authorization.

Use user OAuth, not an assumed service-account identity. Revoke credentials immediately if exposed.

## 4. Proposed repository layout

```text
.github/workflows/blogger-publish.yml
scripts/blogger_publish.py
scripts/content_audit.py
scripts/requirements.txt
tests/test_blogger_publish.py
docs/BLOGGER_AUTOMATION.md
publishing/ledger.json
2025/*.md
2026/*.md
```

Suggested Python dependencies: google-api-python-client, google-auth, google-auth-oauthlib (local bootstrap), Markdown, PyYAML, bleach and pytest. Pin tested versions in a lock file. Parse YAML with safe_load; sanitize rendered HTML using an explicit allowlist that preserves safe code blocks and links. Reject unsafe URL schemes and untrusted embedded scripts.

## 5. Publisher procedure

1. Enumerate year folders and parse metadata; report invalid files without sending API requests.
2. Sort eligible articles by verified date and stable ID.
3. Fetch existing Blogger posts with pagination, including drafts where permitted. Match existing ledger post IDs first, then a unique stable marker or manually verified legacy match. Never rely on title alone.
4. Render Markdown into Blogger-compatible HTML, including headings, tables, code blocks and source links. Do not include duplicate H1 headings if the Blogger theme already renders the post title.
5. Use posts.insert(blogId=..., isDraft=True, body=...) to create a draft. Include title, content and labels. Record the returned post ID immediately in a durable ledger.
6. Retrieve the draft and verify the content. Only after explicit approval, call posts.publish with the post ID. For a verified historical date, test Blogger's publishDate behavior on a disposable draft before enabling backfill. Do not assume arbitrary historical timestamps are preserved.
7. For subsequent approved edits, use posts.patch against the recorded post ID, not another insert. Skip unchanged content hashes.
8. Record source path, stable ID, SHA-256 content hash, Blogger post ID, URL, status and timestamps. Never store credentials in the ledger.
9. On ambiguous create failures, reconcile remote drafts before retrying. Use exponential backoff for transient failures and quota responses, and stop on authentication or permission errors.

Example API initialization:

```python
import os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

creds = Credentials(
    token=None,
    refresh_token=os.environ["BLOGGER_REFRESH_TOKEN"],
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["BLOGGER_CLIENT_ID"],
    client_secret=os.environ["BLOGGER_CLIENT_SECRET"],
    scopes=["https://www.googleapis.com/auth/blogger"],
)
service = build("blogger", "v3", credentials=creds, cache_discovery=False)
blog_id = os.environ["BLOGGER_BLOG_ID"]
# Only after validation, deduplication and approval:
# draft = service.posts().insert(blogId=blog_id, isDraft=True,
#     body={"title": title, "content": html, "labels": labels}).execute()
```

## 6. GitHub Actions design

The following is a proposed workflow template. Do not activate until the scripts, dependency lock, tests and durable ledger implementation exist.

```yaml
name: Blogger publishing
on:
  workflow_dispatch:
    inputs:
      mode:
        description: Publishing mode
        type: choice
        options: [dry-run, draft, publish]
        default: dry-run
  schedule:
    - cron: '30 3 * * *' # 09:00 IST daily
permissions:
  contents: read
concurrency:
  group: blogger-publishing
  cancel-in-progress: false
jobs:
  publish:
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    environment: blogger-publishing
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: pip install -r scripts/requirements.txt
      - run: python -m pytest tests/
      - run: python scripts/blogger_publish.py --mode "$MODE" --limit 2
        env:
          MODE: ${{ inputs.mode || 'draft' }}
          BLOGGER_CLIENT_ID: ${{ secrets.BLOGGER_CLIENT_ID }}
          BLOGGER_CLIENT_SECRET: ${{ secrets.BLOGGER_CLIENT_SECRET }}
          BLOGGER_REFRESH_TOKEN: ${{ secrets.BLOGGER_REFRESH_TOKEN }}
          BLOGGER_BLOG_ID: ${{ secrets.BLOGGER_BLOG_ID }}
```

Scheduled runs default to draft creation, not public publishing. A protected environment can require approval even for scheduled drafts. For unattended public publication, explicitly approve a separate schedule policy and only publish reviewed content. Pin action versions to verified commit SHAs before production. The sample uses read-only repository permissions; implement durable ledger persistence separately (for example a protected state branch with a narrowly scoped writer or an external transactional store). Do not depend on ephemeral runner files or short-lived artifacts for deduplication.

## 7. Backfill and new content

- Audit all existing Blogger posts before importing 2013–2026 archives.
- Dry-run the entire archive and export a report of existing, eligible, invalid and ambiguous matches.
- Begin with one approved draft and inspect it in Blogger.
- Publish one approved article and verify its public URL, date, formatting and labels.
- Increase to a small batch, initially two posts per run, with an explicit quota and stop-on-error policy.
- For new articles, open a content PR, validate metadata and merge only after editorial approval.
- For historical images, use original or properly licensed sources, record creator/source/license, and host approved copies on a suitable image host. Do not hotlink arbitrary search results or generate fake historical photographs.
- Review SEO descriptions, internal links, canonical URLs, mobile rendering and code formatting. Blogger's API does not expose every editor SEO field; configure unsupported fields manually where necessary.

## 8. Acceptance tests and rollback

Test malformed metadata, missing dates, draft exclusion, duplicate IDs, legacy matches, HTML sanitization, token expiration, quota errors, interrupted inserts, ledger recovery and unchanged content. Test against a separate blog first. Keep a backup of existing posts and their IDs. Disable the workflow if unexpected posts appear; revert affected posts to draft or restore prior content after review. Never bulk-delete posts automatically.

## References

- https://developers.google.com/blogger/docs/3.0/using
- https://developers.google.com/blogger/docs/3.0/reference/posts/insert
- https://developers.google.com/blogger/docs/3.0/reference/posts/publish
- https://developers.google.com/identity/protocols/oauth2
- https://docs.github.com/en/actions

## Implementation status

Procedure only. Publisher scripts, workflow activation, OAuth credentials, live API validation and Blogger publication remain pending. Documentation links and API behavior should be verified during implementation.


## 9. Automated internet image discovery, download and publication

### Source policy

For archive years 2013–2024 inclusive, use real, existing internet-sourced images only. Do not invoke image generation services for these years. For 2025 onward, prefer real images; AI-generated illustrations may be used only with explicit editorial approval, clear disclosure and appropriate usage rights. Prefer Wikimedia Commons, Openverse, and official project media or documentation with explicit reuse permission. Search results are candidates, not permission to republish. For an advertising-supported blog, reject noncommercial-only, unknown-license and incompatible no-derivatives assets when transformation is required. Check the original source, attribution requirements, trademarks and any third-party rights. Do not scrape Google Images or bypass access restrictions.

### Per-article discovery

Extract title, category, tags, named technologies and archive year from the Markdown. Generate two or three focused queries, e.g. "Ollama local LLM terminal screenshot", "OpenStack compute architecture diagram", or "GPU server hardware photograph". Query Wikimedia Commons via its MediaWiki API and Openverse via its image search API, respecting provider limits and terms. Rank candidates by topic relevance, source credibility, verified license, image dimensions and historical suitability. For historical posts, verify the image existed by the approved publication date; otherwise label it as a later illustration and require editorial approval. Never present a contemporary screenshot as historical evidence.

Default to one cover image and up to two genuinely useful inline images. Avoid unrelated stock photos, duplicates, watermarks, misleading screenshots and unnecessary logos. If no suitable licensed image is available, mark image_review_required and hold the post for review or allow an explicit text-only override.

### Download and validate

1. Retrieve the original asset URL from the provider metadata, not the search result thumbnail unless its reuse terms are confirmed.
2. Download over HTTPS with timeouts, bounded retries, a descriptive user agent and a maximum response size of 15 MiB. Honor rate limits and Retry-After.
3. Prevent SSRF: allow only approved public image hosts, validate DNS and IP destinations, block loopback/private/link-local addresses and validate every redirect; enforce network-level egress restrictions to mitigate DNS rebinding. Never forward OAuth credentials to image hosts.
4. Check MIME type, file signature and decoded format using Pillow. Reject HTML, executable files, SVG and animated content for this JPEG/PNG pipeline. Reject corrupt images and decompression bombs; cap decoded dimensions/pixel count.
5. Save valid JPEG as .jpg and PNG as .png. Convert other supported static raster formats only when the license permits derivatives. Preserve PNG transparency and avoid unnecessary JPEG recompression. Strip sensitive EXIF metadata where permitted; retain required copyright information in the manifest and visible credit.
6. Require native HD cover images: minimum 1280×720 pixels for a 16:9 cover, preferred 1920×1080 or higher. Preserve aspect ratio and use a landscape composition suitable for the article; crop only when permitted and without losing essential content. Never upscale low-resolution images to pass validation. Preserve aspect ratio and do not crop or modify assets unless permitted. Deduplicate by SHA-256 and optionally perceptual hash.
7. Write files atomically into assets/images/<year>/<article-slug>/ and record the metadata below. Use a review PR or approved durable asset store; do not rely on ephemeral Actions storage.

### Image manifest example

Illustrative schema only; placeholders are not actual licensed assets.

```yaml
article_id: hur-2026-local-ai-example
images:
  - role: cover
    local_path: assets/images/2026/local-ai-example/cover.jpg
    source_page: null
    original_url: null
    creator: null
    license: null
    license_url: null
    retrieved_at: null
    sha256: null
    mime_type: image/jpeg
    width: null
    height: null
    alt: Local AI inference running on a workstation
    caption: null
    modifications: []
    hosted_url: null
    review_status: pending
```

Reject missing source, creator (unless legitimately anonymous), license evidence, hash or review status before public publishing. Preserve required attribution, license notices and modification disclosures in visible article captions. Use descriptive alt text based on the actual image, not keyword stuffing.

### Hosting and Blogger insertion

Blogger API v3 posts.insert accepts HTML content; do not assume it provides a binary image-upload endpoint. Upload approved assets to a controlled public HTTPS object store (for example Google Cloud Storage or Cloudflare R2 with a public custom domain), or use a separately supported Blogger image upload workflow. Keep upload credentials separate from Blogger OAuth. Use immutable object keys derived from the content hash, correct Content-Type and stable URLs. Do not use expiring signed URLs or arbitrary third-party hotlinks. Verify public image responses before creating a Blogger draft.

Insert the cover after the introduction or at the start of the article, and inline images next to relevant sections. Render sanitized figure/img/figcaption HTML with alt text, width and height, source link and required license attribution. Lazy-load inline images where appropriate. Ensure the HTML sanitizer permits these safe attributes and HTTPS image URLs. Test the actual Blogger theme's thumbnail extraction, mobile rendering and social previews; do not assume a particular cover image is selected automatically.

### Proposed integration

```text
scripts/
  image_discovery.py
  image_downloader.py
  image_validator.py
  image_uploader.py
  blogger_publish.py
assets/images/<year>/<article-slug>/
publishing/images/<article-id>.yaml
tests/test_image_pipeline.py
```

Add Pillow and a maintained HTTP client to the tested dependency lock. Configure optional Openverse credentials and separate storage credentials through protected environment secrets. The workflow stages are content audit → image discovery → download/validation → attribution review → upload → Markdown/HTML rendering → Blogger draft → approval → publish. Cache approved assets and reuse manifest records for unchanged articles. In dry-run mode, report proposed searches and candidate metadata without uploading assets or writing Blogger posts. If an image host or provider fails, retry within limits and hold the affected article rather than inserting a broken URL.

### Tests

Cover irrelevant search results, unknown and noncommercial licenses, historical-date mismatches, duplicate images, malformed responses, oversized files, invalid MIME signatures, private-IP redirects, decompression bombs, missing attribution, failed uploads, inaccessible public URLs and interrupted publishing. Verify that a second run does not duplicate downloads, uploads or Blogger posts.

### References

- https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia
- https://www.mediawiki.org/wiki/API:Imageinfo
- https://api.openverse.org/v1/
- https://creativecommons.org/share-your-work/cclicenses/
- https://pillow.readthedocs.io/
- https://developers.google.com/blogger/docs/3.0/reference/posts/insert

Implementation status: image pipeline specification only. No images have been searched, downloaded, licensed, uploaded or published by this documentation change. Verify provider API contracts and licensing during implementation.

### Mandatory HD and editorial suitability gate

- Cover: native minimum 1280×720 after any permitted crop; preferred Full HD 1920×1080, landscape 16:9. Social preview derivative: 1200×630 where permitted.
- Inline screenshots and diagrams: prefer at least 1280 pixels wide, minimum 800 pixels wide for genuinely useful legible technical illustrations; preserve native aspect ratio. Reject unreadable labels and terminal text.
- Prefer original-resolution downloads, not search thumbnails. Reject blurred, pixelated, stretched, heavily compressed, watermarked or misleading assets. Never use AI upscaling to pass the HD gate. Generated substitutes are prohibited for 2013–2024; for 2025 onward they require explicit editorial approval and disclosure.
- Require a direct match to the article's main technology, version where relevant, and subject. A generic AI robot image is not a suitable cover for a specific Ollama tutorial. Prefer authentic product screenshots, hardware photos and accurate architecture diagrams.
- Rank eligible candidates by subject relevance (40%), visual quality and legibility (30%), cover composition (20%), and source credibility (10%). License and historical suitability are mandatory pass/fail checks, not score bonuses. Require editorial review of the top candidate; automated scores are heuristics, not proof of relevance.
- Optimize permitted JPEG derivatives to a target 150–400 KB when achievable without visible quality loss; preserve PNG for crisp screenshots and diagrams, allowing larger files when needed for legibility. Retain approved original assets separately. Verify responsive rendering and cover crop on desktop and mobile.
- If no candidate meets the HD and relevance gate, search alternative approved sources or hold for review. Do not silently lower the cover standard.

### Year-based image policy (mandatory)

- 2013–2024 inclusive: AI-generated images prohibited, including cover and inline images. Use authentic, appropriately licensed internet photographs, screenshots and diagrams. Verify historical provenance and date; hold uncertain candidates for review.
- 2025 onward: real internet images remain preferred. AI-generated editorial illustrations are optional, approval-gated and labeled; never use them as evidence of real events, actual product interfaces or historical photographs.
- Apply the rule using the article archive year, not the automation execution date. Missing or invalid years block image processing. Add tests for 2024 and 2025 boundary cases and reject generated assets for historical articles.
