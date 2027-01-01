---
id: hur-2026-sqlite-wal-chat-history
status: draft
category: Linux & OS
archive_year: 2026
labels:
- SQLite
- Local AI
- Storage
description: Reproduce a stalled SQLite checkpoint with two connections. Use frame counts to distinguish an open reader from a file that is simply being reused.
---

# Why the SQLite WAL grows while you scroll through old AI chats

A desktop assistant stores a few lines of text per turn. Its database looks small. Beside it sits a much larger file ending in `-wal`. Closing the history view seems to help, but the file doesn't always shrink.

Check whether an old read transaction is still open before treating the file size as a leak.

## Give one window yesterday's view

In write-ahead logging mode, SQLite can append changes while another connection reads a consistent snapshot. A checkpoint copies eligible changes back into the main database. It has to stop where advancing further would disturb a reader's view.

Try this Python 3.12 exercise in a disposable directory. It creates its own temporary database and switches off automatic checkpoints on the writer so the pauses are easy to see.

```python
import sqlite3
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = folder + "/chat.db"
    w = sqlite3.connect(path, isolation_level=None)
    r = sqlite3.connect(path, isolation_level=None)
    assert w.execute("PRAGMA journal_mode=WAL").fetchone()[0] == "wal"
    w.execute("PRAGMA wal_autocheckpoint=0")
    w.execute("CREATE TABLE chat(body TEXT)")
    r.execute("BEGIN")
    print(r.execute("SELECT count(*) FROM chat").fetchone())
    for i in range(8):
        w.execute("INSERT INTO chat VALUES (?)", (str(i),))
    checkpoint = "PRAGMA wal_checkpoint(PASSIVE)"
    print(w.execute(checkpoint).fetchone())
    r.execute("COMMIT")
    print(w.execute(checkpoint).fetchone())
    r.close()
    w.close()
```

The initial SELECT matters. A deferred BEGIN alone doesn't establish the snapshot. The reader sees zero messages and keeps that view while the writer commits eight inserts.

## Read the last two numbers

The second number in each checkpoint result counts frames in the log. The third counts frames copied back by the end of the checkpoint. A passive checkpoint can return zero in the first column even when work remains. Compare the last two columns before and after COMMIT.

On SQLite 3.55.0 the test printed `(0, 10, 2)` and then `(0, 10, 10)`. The first checkpoint could copy two of the ten frames. Ending the read transaction let the second checkpoint finish the remaining eight. The exact counts can vary.

If they catch up, look for a history screen that holds a transaction open while a person reads. Fetch one page, release the transaction and render the saved rows. For a consistent export, an intentionally long snapshot may be worth the space.

SQLite can reuse an allocated WAL. Equal frame counts and a large file can coexist. Never delete the sidecar to force a smaller number. It can contain committed messages the main file doesn't yet have.

[SQLite WAL](https://sqlite.org/wal.html) · [Checkpoint results](https://sqlite.org/pragma.html#pragma_wal_checkpoint) · [Python sqlite3](https://docs.python.org/3/library/sqlite3.html)
