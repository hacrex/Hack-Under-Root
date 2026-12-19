"""Discover Wikimedia Commons candidates; search results are not license approval."""
import json
import urllib.parse
import urllib.request

AGENT = "HackUnderRootImageResearch/0.1 (https://github.com/hacrex/Hack-Under-Root)"
LICENSES = {"CC0", "Public domain", "CC BY 4.0", "CC BY-SA 4.0", "CC BY 3.0", "CC BY-SA 3.0", "CC BY 2.0", "CC BY-SA 2.0"}

def search(query, limit=10):
    params = {"action":"query","generator":"search","gsrsearch":query,"gsrnamespace":6,"gsrlimit":min(20,max(1,limit)),"prop":"imageinfo","iiprop":"url|size|mime|extmetadata","format":"json"}
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent":AGENT}), timeout=25) as response:
        data = json.loads(response.read(8*1024*1024))
    rows = []
    for page in data.get("query",{}).get("pages",{}).values():
        for info in page.get("imageinfo",[]):
            meta = info.get("extmetadata",{})
            def value(key):
                return meta.get(key,{}).get("value","")
            if info.get("mime") not in {"image/jpeg","image/png"}: continue
            if info.get("width",0)<1280 or info.get("height",0)<720: continue
            if value("LicenseShortName") not in LICENSES: continue
            rows.append({"title":page["title"],"url":info["url"],"source_page":info.get("descriptionurl"),"width":info["width"],"height":info["height"],"license":value("LicenseShortName"),"license_url":value("LicenseUrl"),"creator":value("Artist"),"source_date":value("DateTimeOriginal"),"review_status":"pending","generated_status":"unknown"})
    return rows
