"""Explicit single-draft operations. Never modify existing live posts."""
from duplicate_detector import matches

def verify_draft(service,blog_id,post_id,marker):
    row=service.posts().get(blogId=blog_id,postId=post_id,view="ADMIN").execute()
    if row.get("status","").lower()!="draft" or marker not in row.get("labels",[]):
        raise ValueError("Expected owned draft")
    return row

def update_draft(service,blog_id,post_id,marker,title,content,labels):
    verify_draft(service,blog_id,post_id,marker)
    return service.posts().patch(blogId=blog_id,postId=post_id,body={"title":title,"content":content,"labels":list(dict.fromkeys(labels+[marker]))}).execute(num_retries=0)

def publish_draft(service,blog_id,post_id,marker,verified_date,confirmed=False):
    if not confirmed: raise ValueError("Explicit publication confirmation required")
    from datetime import datetime
    dt=datetime.fromisoformat(verified_date)
    if dt.tzinfo is None: raise ValueError("Timezone required")
    verify_draft(service,blog_id,post_id,marker)
    return service.posts().publish(blogId=blog_id,postId=post_id,publishDate=dt.isoformat()).execute(num_retries=0)
