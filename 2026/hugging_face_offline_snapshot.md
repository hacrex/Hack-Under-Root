---
id: hur-2026-hugging-face-offline-snapshot
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Hugging Face
- Local AI
- Offline inference
description: Find broken links in a copied model snapshot and test a portable download from an empty cache before leaving the network.
---

# Why a copied Hugging Face model works on one laptop and fails offline

You copy a model folder to an external drive. The filenames are there, including the weights. On the second machine the loader says it can't open a file you can see in the directory listing.

Check whether you copied a link to the weights. On systems that support symbolic links, the Hugging Face Hub cache can store file contents under `blobs` and let several revisions point at the same data from `snapshots`. Moving one revision on its own can leave the targets behind.

## Test the copy, away from the original cache

Run this Python 3.9+ check from the parent of your transferred `model` directory. It reports both missing targets and dependencies outside the folder.

```python
from pathlib import Path

root = Path("model").resolve(strict=True)
for p in root.rglob("*"):
    if p.is_symlink():
        target = p.resolve()
        if not target.exists():
            print("broken", p)
        elif not target.is_relative_to(root):
            print("external", p)
```

A broken link to a required file explains an immediate failure. An external link is subtler. It can resolve successfully on the laptop that performed the copy, making a rehearsal there look convincing.

Some installations store regular files instead. A quiet run only tells you that this check found no problem links. You could still be missing a tokenizer file or one shard of the weights.

## Prepare a directory you can take with you

On a connected machine with enough free space, use the Hub client to download an approved model into an empty directory. Substitute the repository and full commit ID you've reviewed. Check the licence and repository size first. The example requests the entire revision.

```python
from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="organisation/model-name",
    revision="FULL_COMMIT_ID",
    local_dir="./model",
)
```

Multiple weight formats can make that download considerably larger than the one file your runtime uses. If you narrow the selection, check every shard named by the index as well as the configuration and tokenizer.

Move the directory to a clean test account with network access disabled. Load from the local path with `local_files_only=True` where supported. Run a short generation using the application you intend to carry. A successful tokenizer load proves that you can read the vocabulary. The first generated word makes the test much harder to pass by accident.

[Hub cache layout](https://huggingface.co/docs/huggingface_hub/guides/manage-cache) · [Downloading a revision](https://huggingface.co/docs/huggingface_hub/guides/download) · [Offline loading](https://huggingface.co/docs/transformers/v4.57.1/en/installation) · [Python pathlib](https://docs.python.org/3/library/pathlib.html)
