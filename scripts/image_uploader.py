import os
import hashlib
from urllib.parse import urlsplit
from image_manifest import load_approved

def upload(manifest_path,year):
    from google.cloud import storage
    m,data,info=load_approved(manifest_path,year)
    bucket_name=os.environ["IMAGE_GCS_BUCKET"]
    base=os.environ["IMAGE_PUBLIC_BASE_URL"].rstrip("/")
    u=urlsplit(base)
    if u.scheme!="https" or not u.hostname or u.query or u.fragment or u.username:
        raise ValueError("Invalid public HTTPS base")
    digest=hashlib.sha256(data).hexdigest()
    ext="jpg" if info["format"]=="JPEG" else "png"
    key=f"images/{year}/{digest}.{ext}"
    blob=storage.Client().bucket(bucket_name).blob(key)
    from google.api_core.exceptions import PreconditionFailed
    try:
        blob.cache_control="public, max-age=31536000, immutable"
        blob.metadata={"sha256":digest}
        blob.upload_from_string(data,content_type="image/jpeg" if ext=="jpg" else "image/png",if_generation_match=0)
    except PreconditionFailed:
        blob.reload()
        if (blob.metadata or {}).get("sha256")!=digest:
            raise ValueError("Existing object hash metadata mismatch")
    return base+"/"+key
