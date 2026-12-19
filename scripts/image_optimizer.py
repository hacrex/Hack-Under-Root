from io import BytesIO
from PIL import Image, ImageOps
from image_validator import validate

def optimize(data, allow_derivatives=False):
    info=validate(data)
    if not allow_derivatives:
        return data,info
    with Image.open(BytesIO(data)) as original:
        im=ImageOps.exif_transpose(original)
        # Preserve native dimensions and transparency; no upscaling or crop.
        out=BytesIO()
        if info["format"]=="JPEG":
            im.convert("RGB").save(out,format="JPEG",quality=88,optimize=True,progressive=True)
        else:
            im.save(out,format="PNG",optimize=True)
        result=out.getvalue()
    if len(result)>=len(data):
        return data,info
    return result,validate(result)
