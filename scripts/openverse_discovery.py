"""Research candidates only. External hosts are not authorized for automated downloads."""
import json
from urllib.parse import urlencode
from urllib.request import Request,urlopen

def search(query):
    url="https://api.openverse.org/v1/images/?"+urlencode({"q":query,"license_type":"commercial","page_size":10})
    with urlopen(Request(url,headers={"User-Agent":"HackUnderRoot/1.0"}),timeout=25) as r:
        data=json.loads(r.read(4*1024*1024))
    return [{"title":x.get("title"),"source_page":x.get("foreign_landing_url"),"url":x.get("url"),"license":x.get("license"),"creator":x.get("creator"),"width":x.get("width"),"height":x.get("height"),"review_status":"pending","generated_status":"unknown"} for x in data.get("results",[]) if (x.get("width") or 0)>=1280 and (x.get("height") or 0)>=720]
