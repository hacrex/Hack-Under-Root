import sys
from pathlib import Path
from io import BytesIO
import pytest
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from image_validator import validate, approved
from image_downloader import download

def image(size):
    b=BytesIO()
    Image.new("RGB",size).save(b,format="PNG")
    return b.getvalue()

def test_hd():
    assert validate(image((1920,1080)))["format"]=="PNG"

def test_small():
    with pytest.raises(ValueError): validate(image((640,480)))

def test_host():
    with pytest.raises(ValueError): download("https://127.0.0.1/test.png","unused")

def test_year_boundary():
    m={"review_status":"approved","source_page":"example","license":"CC0","creator":"example","sha256":"example","generated_status":"generated","ai_disclosure":True}
    assert not approved(m,2024)
    assert approved(m,2025)
    m["generated_status"]="unknown"
    assert not approved(m,2025)
