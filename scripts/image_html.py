from html import escape
from urllib.parse import urlsplit


def https(value):
    u = urlsplit(value)
    if u.scheme != "https" or not u.hostname or u.username is not None:
        raise ValueError("HTTPS URL required")
    return escape(value, quote=True)


def credit(manifest):
    if manifest.get("review_status") != "approved":
        raise ValueError("Unapproved image")
    creator = escape(manifest["creator"])
    if manifest.get("creator_url"):
        creator = f'<a href="{https(manifest["creator_url"])}">{creator}</a>'
    title = escape(manifest.get("title") or "Source")
    license_name = escape(manifest["license"])
    disclosure = " · AI-generated illustration" if manifest.get("generated_status") == "generated" else ""
    modifications = escape(str(manifest.get("modifications") or "None"))
    return (f'{creator} · <a href="{https(manifest["source_page"])}">{title}</a> · '
            f'<a href="{https(manifest["license_url"])}">{license_name}</a>{disclosure}'
            f' · Modifications: {modifications}')


def figure(manifest, info, hosted_url):
    caption = credit(manifest)
    alt = escape(manifest["alt"], quote=True)
    return (f'<figure><img src="{https(hosted_url)}" alt="{alt}" '
            f'width="{int(info["width"])}" height="{int(info["height"])}">'
            f'<figcaption>{caption}</figcaption></figure>')
