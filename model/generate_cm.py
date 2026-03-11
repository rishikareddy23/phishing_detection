import torch
import torch.nn.functional as F
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
import numpy as np

# -------------------------
# Load Model
# -------------------------
MODEL_NAME = "ealvaradob/bert-finetuned-phishing"

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)

model.to(device)
model.eval()

# -------------------------
# Sample Test Data
# (label: 0 = SAFE, 1 = UNSAFE)
# -------------------------

test_data = [
    ("https://google.com", 0),
    ("https://amazon.in", 0),
    ("https://sbi.co.in", 0),
    ("http://paypal-login-secure.xyz", 1),
    ("http://bank-verification-alert.com", 1),
    ("http://update-your-password-now.ru", 1),
]

true_labels = []
predictions = []

# -------------------------
# Run Predictions
# -------------------------

for url, label in test_data:
    encoding = tokenizer(
        url,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=64
    )

    input_ids = encoding["input_ids"].to(device)
    attention_mask = encoding["attention_mask"].to(device)

    with torch.no_grad():
        outputs = model(input_ids=input_ids, attention_mask=attention_mask)
        probs = F.softmax(outputs.logits, dim=1)
        _, pred = torch.max(probs, dim=1)

    true_labels.append(label)
    predictions.append(pred.item())

# -------------------------
# Generate Confusion Matrix
# -------------------------

cm = confusion_matrix(true_labels, predictions)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["SAFE", "UNSAFE"]
)

disp.plot(cmap="Blues")

plt.title("Confusion Matrix - PhishGuard Model")
plt.savefig("confusion_matrix.png")
plt.close()

print("Confusion Matrix saved in confusion_matrix.png")