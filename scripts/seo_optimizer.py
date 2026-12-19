import re
from html import unescape

def metadata(article):
    m=article["meta"]
    title=" ".join(article["title"].split())
    description=m.get("description") or re.sub(r"[#*`]", "", article["body"])
    description=" ".join(unescape(str(description)).split())
    if len(description)>160: description=description[:157].rsplit(" ",1)[0]+"..."
    labels=m.get("labels") or m.get("tags") or [m.get("category","Technology")]
    if not isinstance(labels,list) or not all(isinstance(x,str) for x in labels):
        raise ValueError("Labels must be a list of strings")
    if any(x.strip().casefold().startswith("hur-") for x in labels):
        raise ValueError("Labels starting with hur- are reserved for publication IDs")
    return {"title":title,"description":description,"labels":list(dict.fromkeys(x.strip() for x in labels if x.strip()))[:8]}
