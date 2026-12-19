"""Transactional reservations. Keep one durable ledger per blog."""
import sqlite3


class Ledger:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row
        with self.db:
            self.db.execute("""CREATE TABLE IF NOT EXISTS posts (
                article_id TEXT PRIMARY KEY, digest TEXT NOT NULL, state TEXT NOT NULL,
                post_id TEXT UNIQUE, url TEXT, target TEXT)""")
            if "target" not in [r[1] for r in self.db.execute("PRAGMA table_info(posts)")]:
                self.db.execute("ALTER TABLE posts ADD COLUMN target TEXT")
            self.db.execute("CREATE TABLE IF NOT EXISTS owner (id INTEGER PRIMARY KEY, blog TEXT)")

    def bind(self, blog):
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO owner VALUES (1,?)", (blog,))
            if self.db.execute("SELECT blog FROM owner").fetchone()[0] != blog:
                raise ValueError("Ledger belongs to another blog")

    def checkpoint(self):
        """SQLite commits are already durable. Remote stores override this hook."""

    def reserve(self, article_id, digest):
        with self.db:
            cur = self.db.execute("INSERT OR IGNORE INTO posts(article_id,digest,state) VALUES (?,?,'reserved')",
                                  (article_id, digest))
        if cur.rowcount:
            self.checkpoint()
        return cur.rowcount == 1

    def transition(self, article_id, previous, state, *, post_id=None, url=None,
                   digest=None, target=None):
        with self.db:
            cur = self.db.execute("""UPDATE posts SET state=?,post_id=COALESCE(?,post_id),
                url=COALESCE(?,url),digest=COALESCE(?,digest),target=COALESCE(?,target)
                WHERE article_id=? AND state=?""",
                (state, post_id, url, digest, target, article_id, previous))
            if cur.rowcount != 1:
                raise ValueError("Unexpected ledger state. Reconcile before continuing")
        self.checkpoint()

    def record_draft(self, article_id, post_id, url=None):
        if not post_id:
            raise ValueError("Missing remote ID")
        self.transition(article_id, "reserved", "draft", post_id=post_id, url=url)

    def get(self, article_id):
        row = self.db.execute("SELECT * FROM posts WHERE article_id=?", (article_id,)).fetchone()
        return dict(row) if row else None

    def close(self):
        self.db.close()
