import unicodedata

def normalize(title):
    return " ".join(unicodedata.normalize("NFKC",title).casefold().split())

def existing(service,blog_id):
    rows={}
    for status in ("LIVE","DRAFT","SCHEDULED"):
        token=None
        while True:
            args={"blogId":blog_id,"status":[status],"view":"ADMIN","maxResults":100,"fetchBodies":False}
            if token: args["pageToken"]=token
            page=service.posts().list(**args).execute(num_retries=3)
            for item in page.get("items",[]): rows[item["id"]]=item
            token=page.get("nextPageToken")
            if not token: break
    return list(rows.values())

def matches(rows,title,marker):
    return [r for r in rows if normalize(r.get("title",""))==normalize(title) or marker in r.get("labels",[])]
