import re

def rank(candidates, title):
    words = set(re.findall(r"[a-z0-9]+",title.lower())) - {"the","a","an","with","for","and","of","to","in"}
    def score(c):
        terms = set(re.findall(r"[a-z0-9]+",c.get("title","").lower()))
        relevance = len(words & terms)/max(1,len(words))
        w,h = c.get("width",0),c.get("height",0)
        hd = min(1,w/1920,h/1080)
        aspect = max(0,1-abs(w/max(1,h)-16/9))
        return (w>=1920 and h>=1080, 40*relevance+30*hd+20*aspect+10)
    return sorted(candidates,key=score,reverse=True)
