import re
from utils.predictor import predict_url

try:
    import pytesseract
    from PIL import Image
    TESSERACT_AVAILABLE = True
except ImportError:
    TESSERACT_AVAILABLE = False


def extract_and_analyze_url(image_path):
    """
    Extract URLs from an image using OCR and analyze with BERT model.

    Args:
        image_path: Path to the image file.

    Returns:
        Tuple of (result: str, confidence: float) if URL found,
        or error string if no URL detected or Tesseract unavailable.
    """
    if not TESSERACT_AVAILABLE:
        return "Tesseract OCR is not installed. Install with: brew install tesseract (macOS) or apt install tesseract-ocr (Linux)"

    # Read image
    img = Image.open(image_path)

    # Extract text via OCR
    text = pytesseract.image_to_string(img)

    # Find URLs using regex
    urls = re.findall(r'(https?://\S+)', text)

    if not urls:
        return "No URL detected in the uploaded screenshot"

    # Take first detected URL
    url = urls[0]

    # Send to BERT model — returns (result, confidence)
    return predict_url(url)