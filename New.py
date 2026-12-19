"""Compatibility entry point for a read-only archive preview."""
import runpy
import sys
from pathlib import Path

if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    sys.path.insert(0, str(root / "scripts"))
    sys.argv = [sys.argv[0], "--mode", "dry-run"]
    runpy.run_module("blogger_publish", run_name="__main__")
