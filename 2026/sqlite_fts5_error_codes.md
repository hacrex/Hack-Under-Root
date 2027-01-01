---
id: hur-2026-sqlite-fts5-error-codes
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- SQLite
- Full-text search
- Local AI
description: Reproduce a punctuation mismatch in SQLite FTS5. Give an offline support assistant an exact lookup for ticket IDs and a separate search for symptoms.
---

# SQLite found ERR 42 when you searched for ERR-42. Is that a bug?

A technician asks a local support assistant for the procedure attached to `ERR-42`. The top result describes `ERR 42` from another product. Putting the code in quotes seems like the obvious fix. Try that before betting a repair on it.

## Put three lookalikes in a tiny index

This example needs Python with SQLite FTS5 enabled. It uses an in-memory database, so rerunning it starts from scratch.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE VIRTUAL TABLE notes USING fts5(code, body)")
db.executemany("INSERT INTO notes VALUES (?, ?)", [
    ("ERR-42", "Paper tray empty"),
    ("ERR 42", "Cover open"),
    ("ERR-420", "Feed roller stalled"),
])
phrase = 'SELECT code FROM notes WHERE code MATCH ? ORDER BY rowid'
exact = 'SELECT code FROM notes WHERE code = ? ORDER BY rowid'
print(db.execute(phrase, ('"ERR-42"',)).fetchall())
print(db.execute(exact, ("ERR-42",)).fetchall())
```

The phrase query returns both `ERR-42` and `ERR 42`. The equality check returns only `ERR-42`. Neither returns `ERR-420`.

FTS5's default unicode61 tokenizer treats the hyphen here as a separator. The first two identifiers produce the same adjacent tokens. The quotes ask for that token sequence. They cannot restore punctuation discarded during indexing. The third identifier contains the token 420, which explains why it drops out.

## Decide what the user typed

For a large manual collection, put product and original code in an ordinary table with a combined index. Use the row ID to find the corresponding text. Reserve full-text search for descriptions such as “roller turns but paper stays put”.

If a user supplies only the code and two products share it, ask for the model number. An exact string match still leaves two plausible repairs.

You could configure the tokenizer to keep hyphens. Then test what happens when a person types the code with a space, and rebuild the affected index before comparing results. Keeping both lookups gives the assistant a useful fallback. It can offer similar symptoms without passing off a different fault code as an exact match.

[SQLite FTS5](https://www.sqlite.org/fts5.html) · [Python sqlite3](https://docs.python.org/3/library/sqlite3.html)
