import io
import os
import re
import shutil
from PIL import Image
import pytesseract


def _ensure_tesseract_cmd():
    if shutil.which("tesseract"):
        return

    candidate_paths = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    ]
    for candidate in candidate_paths:
        if os.path.exists(candidate):
            pytesseract.pytesseract.tesseract_cmd = candidate
            return

    env_path = os.environ.get("TESSERACT_CMD")
    if env_path and os.path.exists(env_path):
        pytesseract.pytesseract.tesseract_cmd = env_path
        return


def extract_medicine_info_from_bytes(image_bytes: bytes) -> dict:
    """Extract medicine name, batch number, and expiry date from image bytes."""
    _ensure_tesseract_cmd()
    image = Image.open(io.BytesIO(image_bytes))
    image = image.convert("RGB")
    text = pytesseract.image_to_string(image, lang="eng")
    return parse_ocr_text(text)

def parse_ocr_text(text: str) -> dict:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    joined = " ".join(lines)

    batch_match = re.search(
        r"(?:Batch|BATCH|Batch No\.?|BNo\.?|BN)\s*[:\-]?\s*([A-Z0-9-]+)",
        joined,
    )
    expiry_match = re.search(
        r"(?:Exp(?:iry)? Date|EXP(?:IRY)? DATE|EXP|Expiry|Use by)\s*[:\-]?\s*([0-9]{2}[\/\-.][0-9]{2}[\/\-.][0-9]{2,4}|[0-9]{4}[\/\-.][0-9]{2}[\/\-.][0-9]{2}|[0-9]{2}[\/\-.][0-9]{2})",
        joined,
    )

    medicine_name = None
    for line in lines:
        if re.search(r"(?:Batch|Exp|EXP|Mfg|Manufacturer|Use by|Composition)", line, re.I):
            continue
        if len(line) > 2:
            medicine_name = line
            break

    return {
        "medicine_name": medicine_name or "",
        "batch_number": batch_match.group(1) if batch_match else "",
        "expiry_date": expiry_match.group(1) if expiry_match else "",
        "raw_text": text,
    }

def extract_medicine_info_from_path(image_path: str) -> dict:
    with open(image_path, "rb") as f:
        return extract_medicine_info_from_bytes(f.read())
