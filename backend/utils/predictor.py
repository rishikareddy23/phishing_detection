import torch
import torch.nn.functional as F
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# -----------------------------
# Device Setup
# -----------------------------
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {DEVICE}")

# -----------------------------
# Working Phishing Detection Model
# -----------------------------
MODEL_NAME = "ealvaradob/bert-finetuned-phishing"

print("Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

print("Loading model...")
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)

model.to(DEVICE)
model.eval()

print("Model loaded successfully!")


# -----------------------------
# Prediction Function
# -----------------------------
def predict_url(url):
    """
    Predict whether a URL is SAFE or UNSAFE (phishing).

    Args:
        url: The URL string to analyze.

    Returns:
        Tuple of (result: str, confidence: float)
        result is "SAFE" or "UNSAFE"
        confidence is a float between 0.0 and 1.0
    """
    encoding = tokenizer(
        url,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=64
    )

    input_ids = encoding["input_ids"].to(DEVICE)
    attention_mask = encoding["attention_mask"].to(DEVICE)

    with torch.no_grad():
        outputs = model(
            input_ids=input_ids,
            attention_mask=attention_mask
        )

        probabilities = F.softmax(outputs.logits, dim=1)
        confidence, prediction = torch.max(probabilities, dim=1)

    prediction = prediction.item()
    confidence = confidence.item()

    if prediction == 1:
        result = "UNSAFE"
    else:
        result = "SAFE"

    return result, confidence