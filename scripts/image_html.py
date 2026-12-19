from html import escape
from urllib.parse import urlsplit

def https(value):
    u=urlsplit(value)
    if u.scheme!="https" or not u.hostname or u.username:
        raise ValueError("HTTPS URL required")
    return escape(value,quote=True)

def figure(manifest,info,hosted_url):
    if manifest.get("review_status")!="approved":
        raise ValueError("Unapproved image")
    alt=escape(manifest["alt"],quote=True)
    creator=escape(manifest["creator"])
    title=escape(manifest.get("title") or "Source")
    license_name=escape(manifest["license"])
    disclosure=" · AI-generated illustration" if manifest.get("generated_status")=="generated" else ""
    modifications=escape(str(manifest.get("modifications") or "None"))
    return (f'<figure><img src="{https(hosted_url)}" alt="{alt}" width="{int(info["width"])}" height="{int(info["height"])}">'
            f'<figcaption>{creator} · <a href="{https(manifest["source_page"])}">{title}</a> · '
            f'<a href="{https(manifest["license_url"])}">{license_name}</a>{disclosure} · Modifications: {modifications}</figcaption></figure>')
