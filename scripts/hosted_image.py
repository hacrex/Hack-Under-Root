import hashlib
import urllib.request
from image_downloader import NoRedirect
from image_validator import MAX_BYTES,validate
from image_manifest import load_approved
from image_uploader import upload
from image_html import figure

def cover(manifest_path,year):
    m,data,info=load_approved(manifest_path,year)
    url=upload(manifest_path,year)
    opener=urllib.request.build_opener(NoRedirect())
    with opener.open(urllib.request.Request(url,headers={"User-Agent":"HackUnderRoot/1.0"}),timeout=25) as response:
        if response.headers.get_content_type() != {"JPEG":"image/jpeg","PNG":"image/png"}[info["format"]]:
            raise ValueError("Unexpected hosted image type")
        remote=response.read(MAX_BYTES+1)
    validate(remote)
    if hashlib.sha256(remote).hexdigest()!=m["sha256"]:
        raise ValueError("Hosted image differs from approved image")
    return figure(m,info,url)
