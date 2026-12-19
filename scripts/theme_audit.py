import json
from pathlib import Path
import xml.etree.ElementTree as ET

def audit(path):
    raw=path.read_text(encoding="utf-8")
    checks={k:needle.lower() in raw.lower() for k,needle in {"canonical":"canonical","viewport":"viewport","structured_data":"application/ld+json","description":"description","open_graph":"og:title","analytics":"gtag","adsense":"adsbygoogle"}.items()}
    try: ET.fromstring(raw); checks["xml_valid"]=True
    except ET.ParseError: checks["xml_valid"]=False
    return {"path":str(path),"checks":checks}

if __name__=="__main__":
    print(json.dumps([audit(p) for p in Path(".").rglob("*.xml") if ".git" not in p.parts],indent=2))
