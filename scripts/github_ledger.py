"""GitHub Contents API checkpoint with optimistic locking on the prior blob SHA."""
import base64
import json
import os
import re

import requests
from publication_ledger import Ledger


class GitHubLedger(Ledger):
    def __init__(self, blog, session=None):
        super().__init__(":memory:")
        self.blog = blog
        repo = os.environ["STATE_REPOSITORY"]
        if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo) or not blog.isdecimal():
            raise ValueError("Invalid state repository or blog")
        self.endpoint = f"https://api.github.com/repos/{repo}/contents/ledger-{blog}.json"
        self.http = session or requests.Session()
        self.http.headers.update({"Authorization": "Bearer " + os.environ["STATE_TOKEN"]})
        response = self.http.get(self.endpoint, params={"ref": "blogger-state"},
                                 timeout=25, allow_redirects=False)
        response.raise_for_status()
        data = response.json()
        self.sha = data["sha"]
        snapshot = json.loads(base64.b64decode(data["content"]))
        if snapshot["version"] != 1 or snapshot["blog"] != blog:
            raise ValueError("Unexpected state file")
        with self.db:
            self.db.executemany("INSERT INTO posts VALUES (:article_id,:digest,:state,:post_id,:url,:target)",
                                snapshot["posts"])
        self.bind(blog)

    def checkpoint(self):
        rows = [dict(r) for r in self.db.execute("SELECT * FROM posts ORDER BY article_id")]
        snapshot = json.dumps(dict(version=1, blog=self.blog, posts=rows), indent=2)
        payload = dict(branch="blogger-state", sha=self.sha, message="Checkpoint Blogger state",
                       content=base64.b64encode(snapshot.encode()).decode())
        # A concurrent change, timeout or lost response stops this runner before
        # another Blogger operation. Reload from GitHub on the next invocation.
        response = self.http.put(self.endpoint, json=payload, timeout=25, allow_redirects=False)
        response.raise_for_status()
        self.sha = response.json()["content"]["sha"]
