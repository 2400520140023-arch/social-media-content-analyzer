import os
import io
from PIL import Image
import pytesseract
import requests
from dotenv import load_dotenv

load_dotenv()
OCRSPACE_API_KEY = os.getenv("OCRSPACE_API_KEY", "").strip()

def ocr_image_pytesseract(image_bytes: bytes, lang: str = 'eng') -> str:
    try:
        img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        return pytesseract.image_to_string(img, lang=lang)
    except Exception as e:
        raise RuntimeError(f"pytesseract OCR failed: {e}")

def ocr_image_ocrspace(image_bytes: bytes) -> str:
    url = "https://api.ocr.space/parse/image"
    files = {"file": ("image.jpg", image_bytes)}
    data = {"isOverlayRequired": False, "language": "eng"}
    if OCRSPACE_API_KEY:
        data["apikey"] = OCRSPACE_API_KEY
    resp = requests.post(url, files=files, data=data, timeout=30)
    resp.raise_for_status()
    result = resp.json()
    if result.get("IsErroredOnProcessing"):
        raise RuntimeError("OCR.Space processing error: " + str(result.get("ErrorMessage")))
    parsed = result.get("ParsedResults") or []
    return "\n".join([p.get("ParsedText", "") for p in parsed])

def robust_ocr(image_bytes: bytes) -> str:
    try:
        text = ocr_image_pytesseract(image_bytes)
        if text and len(text.strip()) > 5:
            return text
    except Exception:
        pass
    return ocr_image_ocrspace(image_bytes)
