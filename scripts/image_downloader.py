"""Download only from fixed media hosts; never follow redirects."""
import hashlib
import urllib.parse
import urllib.request
from pathlib import Path
from image_validator import validate, MAX_BYTES
from image_discovery import AGENT

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None

def allowed(url):
    parsed = urllib.parse.urlsplit(url)
    return parsed.scheme == "https" and parsed.netloc in {"upload.wikimedia.org"}

def download(url, directory):
    if not allowed(url):
        raise ValueError("Unapproved image host")
    opener = urllib.request.build_opener(NoRedirect())
    with opener.open(urllib.request.Request(url,headers={"User-Agent":AGENT}),timeout=30) as response:
        mime = response.headers.get_content_type()
        if mime not in {"image/jpeg","image/png"}: raise ValueError("Unexpected MIME type")
        data = response.read(MAX_BYTES+1)
    info = validate(data)
    if mime != {"JPEG":"image/jpeg","PNG":"image/png"}[info["format"]]: raise ValueError("MIME mismatch")
    digest = hashlib.sha256(data).hexdigest()
    directory = Path(directory)
    directory.mkdir(parents=True,exist_ok=True)
    path = directory / (digest + (".jpg" if info["format"]=="JPEG" else ".png"))
    if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("Existing candidate file has changed")
    if not path.exists():
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(data)
        tmp.replace(path)
    return {**info,"sha256":digest,"local_path":str(path)}
