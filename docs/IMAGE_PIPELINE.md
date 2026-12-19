# Find and review cover photos

Use the repository root and the Python environment from the [publishing runbook](BLOGGER_PUBLISHING_RUNBOOK.md).

```bash
python scripts/image_pipeline.py 2025/whisper_local_speech_recognition.md --provider openverse --query microphone --download
python scripts/image_pipeline.py 2026/local_ai_hardware_memory_planning.md --pinned --download
python scripts/bulk_image_collection.py --year 2026 --limit 3 --provider both --download
python scripts/collect_pinned.py
```

A query searches Commons and Openverse by default. Openverse is filtered to large, wide Wikimedia records suitable for commercial review. The downloader accepts only HTTPS originals on upload.wikimedia.org and refuses redirects. Omitting --download previews results in the query and bulk commands. The final command retrieves the entire [shortlist](../publishing/candidates.json) using source URLs and verifies the expected SHA-256. The manual photo-review workflow runs this command. On a public repository its artifacts can be downloaded by signed-in readers. Run locally for private review.

Each article gets a pending directory under assets/images/YEAR/ARTICLE with candidates.json and up to three photos. These files are ignored by Git. The shortlist contains attribution, license, URL, native dimensions, hash and proposed alt text. Review the source page, creator, license, third-party rights, subject, crop, image quality and provenance before accepting a photo. A license filter cannot establish those rights on its own.

## Approve a shortlisted photograph

Only after reviewing the exact downloaded file, run the following for that article.

```bash
python scripts/prepare_cover.py 2026/local_ai_hardware_memory_planning.md --confirm-authentic-rights-and-relevance
```

For 2013–2024 also require --confirm-historical-provenance. Check the dated source against the article's original context. Generated images are forbidden for these years. The helper only stages authentic photographs. It copies the selected original to a hash-based filename and creates publishing/images/ARTICLE_ID.yaml. Review those two files together before committing. It never uploads or publishes.

New candidates require a reviewed entry in publishing/candidates.json, keyed by article path, with one record following the existing examples. Prefer native 1920×1080 or larger. The decoder enforces 1280×720 minimum, 40 million pixels maximum, JPEG or PNG, one frame, 15 MiB maximum and no upscaling. For opted-in derivatives, verify permission and document all changes. Recompute the digest and filename before hosting.
