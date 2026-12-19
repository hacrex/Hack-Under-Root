import argparse
import json
import subprocess
import sys
import time
from content_parser import discover

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--year",type=int,required=True)
    p.add_argument("--limit",type=int,default=5)
    p.add_argument("--download",action="store_true")
    p.add_argument("--provider",choices=["both","commons","openverse"],default="both")
    a=p.parse_args()
    if not 2013<=a.year<=2026 or not 1<=a.limit<=20: p.error("Invalid year or limit")
    paths=[x for x in discover(".") if x.parent.name==str(a.year)]
    results=[]
    for path in paths[:a.limit]:
        cmd=[sys.executable,"scripts/image_pipeline.py",str(path),"--provider",a.provider]
        if a.download: cmd.append("--download")
        try:
            r=subprocess.run(cmd,capture_output=True,text=True,timeout=180)
            results.append({"article":str(path),"returncode":r.returncode,"output":r.stdout,"error":r.stderr})
        except subprocess.TimeoutExpired:
            results.append({"article":str(path),"error":"timeout"})
        time.sleep(2)
    print(json.dumps(results,indent=2))

if __name__=="__main__":
    main()
