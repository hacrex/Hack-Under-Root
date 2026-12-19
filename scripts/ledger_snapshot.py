"""Export a consistent SQLite snapshot for backup on persistent storage."""
import sqlite3
from pathlib import Path

def snapshot(source,destination):
    src=Path(source).resolve()
    dst=Path(destination).resolve()
    if not src.is_file() or dst.exists() or src==dst: raise ValueError("Invalid backup paths")
    with sqlite3.connect(src) as a, sqlite3.connect(dst) as b:
        a.backup(b)
        if b.execute("PRAGMA integrity_check").fetchone()[0]!="ok": raise ValueError("Invalid backup")
