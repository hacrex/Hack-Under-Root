from io import BytesIO
from PIL import Image

MAX_BYTES = 15 * 1024 * 1024
Image.MAX_IMAGE_PIXELS = 40_000_000

def validate(data):
    if len(data)>MAX_BYTES: raise ValueError("Image exceeds download limit")
    with Image.open(BytesIO(data)) as im:
        if im.format not in {"JPEG","PNG"}: raise ValueError("Unsupported format")
        if getattr(im,"n_frames",1)!=1: raise ValueError("Animated image")
        if im.width<1280 or im.height<720 or im.width*im.height>40_000_000: raise ValueError("Invalid cover dimensions")
        result = {"format":im.format,"width":im.width,"height":im.height}
        im.verify()
    with Image.open(BytesIO(data)) as im:
        im.load()
    return result

def approved(manifest, year):
    if manifest.get("review_status")!="approved": return False
    if not all(manifest.get(k) for k in ("source_page","license","creator","sha256")): return False
    if year<=2024:
        return manifest.get("generated_status")=="authentic" and manifest.get("historical_review")=="approved"
    return manifest.get("generated_status")=="authentic" or (manifest.get("generated_status")=="generated" and manifest.get("ai_disclosure") is True)
