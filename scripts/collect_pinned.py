"""Fetch only shortlisted source URLs. A digest mismatch fails the review job."""
import json
from pathlib import Path
import subprocess
import sys
import time


def main():
    pins = json.loads(Path("publishing/candidates.json").read_text(encoding="utf-8"))
    failed = []
    for article in sorted(pins):
        command = [sys.executable, "scripts/image_pipeline.py", article, "--pinned", "--download"]
        if subprocess.run(command, timeout=150).returncode:
            failed.append(article)
        time.sleep(1)
    if failed:
        raise SystemExit(f"Could not verify {failed}")


if __name__ == "__main__":
    main()
