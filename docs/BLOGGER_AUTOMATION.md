# Automated Markdown Publishing to Blogger

Target blog: https://hackunderroot.blogspot.in/

## 1. Architecture

GitHub year folders → GitHub Actions → Python content validator → Markdown-to-HTML renderer → Blogger API v3 → publication ledger.

GitHub remains the source of truth. Blogger remains the public website. This document records design and review policies. Follow the linked runbook for executable commands.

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

## 4. Operations

Use the [tested command sequence](BLOGGER_PUBLISHING_RUNBOOK.md) and [release checklist](RELEASE_CHECKLIST.md). Only a separate test blog is supported for writes. The daily schedule runs a dry-run.

## References

- https://developers.google.com/blogger/docs/3.0/using
- https://developers.google.com/blogger/docs/3.0/reference/posts/insert
- https://developers.google.com/blogger/docs/3.0/reference/posts/publish
- https://developers.google.com/identity/protocols/oauth2
- https://docs.github.com/en/actions

## 5. Automated internet image discovery, download and publication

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

### Review and hosting

Follow the [photo guide](IMAGE_PIPELINE.md) and [Pages deployment procedure](IMAGE_HOSTING.md).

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
