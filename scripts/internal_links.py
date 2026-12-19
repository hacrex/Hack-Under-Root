import re
from html import escape
from urllib.parse import urlsplit

def related(article,catalog,blog_host,limit=3):
    def tokens(s): return set(re.findall(r"[a-z0-9]+",s.lower()))-{"the","a","and","of","for","to","in","with"}
    words=tokens(article["title"])
    ranked=[]
    for row in catalog:
        if row.get("id")==article["meta"].get("id") or row.get("state")!="published": continue
        url=row.get("url","")
        u=urlsplit(url)
        if u.scheme!="https" or u.netloc!=blog_host: continue
        score=len(words & tokens(row["title"]))
        if score: ranked.append((score,row["title"],url))
    return sorted(set(ranked),reverse=True)[:limit]

def render_links(rows):
    if not rows: return ""
    return "<h2>Related articles</h2><ul>"+"".join(f'<li><a href="{escape(url,quote=True)}">{escape(title)}</a></li>' for _,title,url in rows)+"</ul>"
