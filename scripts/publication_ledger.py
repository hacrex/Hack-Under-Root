"""Local transactional ledger; use durable storage, not ephemeral CI runners."""
import sqlite3

class Ledger:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS posts (article_id TEXT PRIMARY KEY, digest TEXT NOT NULL, state TEXT NOT NULL, post_id TEXT UNIQUE, url TEXT)")
        self.db.commit()

    def reserve(self,article_id,digest):
        with self.db:
            cur=self.db.execute("INSERT OR IGNORE INTO posts VALUES (?,?, 'reserved',NULL,NULL)",(article_id,digest))
            return cur.rowcount==1

    def record_draft(self,article_id,post_id,url=None):
        if not post_id: raise ValueError("Missing remote ID")
        with self.db:
            cur=self.db.execute("UPDATE posts SET state='draft',post_id=?,url=? WHERE article_id=? AND state='reserved'",(post_id,url,article_id))
            if cur.rowcount!=1: raise ValueError("No reserved article; reconcile manually")

    def get(self,article_id):
        row=self.db.execute("SELECT article_id,digest,state,post_id,url FROM posts WHERE article_id=?",(article_id,)).fetchone()
        return dict(zip(("article_id","digest","state","post_id","url"),row)) if row else None

    def close(self):
        self.db.close()
