# import torch
# import torch.nn as nn
# import pandas as pd
# from sklearn.model_selection import train_test_split
# from transformers import BertTokenizer, BertForSequenceClassification, Trainer, TrainingArguments
# from datasets import Dataset

# DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# # ------------------------
# # Load Dataset
# # ------------------------
# df = pd.read_csv("dataset.csv")   # Must contain: url,label
# df.columns = ["url", "label"]

# train_texts, val_texts, train_labels, val_labels = train_test_split(
#     df["url"].tolist(),
#     df["label"].tolist(),
#     test_size=0.2,
#     random_state=42
# )

# # ------------------------
# # Tokenizer
# # ------------------------
# tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")

# train_encodings = tokenizer(train_texts, truncation=True, padding=True)
# val_encodings = tokenizer(val_texts, truncation=True, padding=True)

# train_dataset = Dataset.from_dict({
#     "input_ids": train_encodings["input_ids"],
#     "attention_mask": train_encodings["attention_mask"],
#     "labels": train_labels
# })

# val_dataset = Dataset.from_dict({
#     "input_ids": val_encodings["input_ids"],
#     "attention_mask": val_encodings["attention_mask"],
#     "labels": val_labels
# })

# # ------------------------
# # Model
# # ------------------------
# model = BertForSequenceClassification.from_pretrained(
#     "bert-base-uncased",
#     num_labels=2
# )

# # ------------------------
# # Training
# # ------------------------
# training_args = TrainingArguments(
#     output_dir="./saved_model",
#     num_train_epochs=2,
#     per_device_train_batch_size=16,
#     per_device_eval_batch_size=16,
#     evaluation_strategy="epoch",
#     save_strategy="epoch",
#     logging_dir="./logs"
# )

# trainer = Trainer(
#     model=model,
#     args=training_args,
#     train_dataset=train_dataset,
#     eval_dataset=val_dataset
# )

# trainer.train()

# # ------------------------
# # Save Model Properly
# # ------------------------
# model.save_pretrained("./saved_model")
# tokenizer.save_pretrained("./saved_model")

# print("✅ Model trained and saved properly!")






import torch
import pandas as pd
from torch.utils.data import Dataset, DataLoader
from transformers import BertTokenizer, BertForSequenceClassification
from torch.optim import AdamW
from sklearn.model_selection import train_test_split
from tqdm import tqdm

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {DEVICE}")

# ---------------------------
# Load Dataset
# ---------------------------
df = pd.read_csv("data/dataset.csv")

# ---------------------------
# Optional: CPU safe subset
# ---------------------------
if not torch.cuda.is_available():
    print("CPU detected, using smaller subset...")
    df = df.sample(n=300000, random_state=42)

print("Dataset size:", len(df))
print(df["label"].value_counts())

# ---------------------------
# Train / Validation Split
# ---------------------------
train_texts, val_texts, train_labels, val_labels = train_test_split(
    df["url"].tolist(),
    df["label"].tolist(),
    test_size=0.1,
    random_state=42
)

print(f"Training samples: {len(train_texts)}, Validation samples: {len(val_texts)}")

# ---------------------------
# Tokenizer
# ---------------------------
tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")

class URLDataset(Dataset):
    def __init__(self, texts, labels, tokenizer, max_len=128):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_len = max_len

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, idx):
        text = str(self.texts[idx])
        label = int(self.labels[idx])
        encoding = self.tokenizer(
            text,
            truncation=True,
            padding="max_length",
            max_length=self.max_len,
            return_tensors="pt"
        )
        return {
            "input_ids": encoding["input_ids"].squeeze(),
            "attention_mask": encoding["attention_mask"].squeeze(),
            "labels": torch.tensor(label, dtype=torch.long)
        }

train_dataset = URLDataset(train_texts, train_labels, tokenizer)
val_dataset = URLDataset(val_texts, val_labels, tokenizer)

train_loader = DataLoader(train_dataset, batch_size=16, shuffle=True)
val_loader = DataLoader(val_dataset, batch_size=16)

# ---------------------------
# Model
# ---------------------------
model = BertForSequenceClassification.from_pretrained(
    "bert-base-uncased",
    num_labels=2
)
model.to(DEVICE)

optimizer = AdamW(model.parameters(), lr=2e-5)

# ---------------------------
# Training Loop
# ---------------------------
epochs = 2

for epoch in range(epochs):
    model.train()
    total_loss = 0
    print(f"\nEpoch {epoch+1}/{epochs}")
    for batch in tqdm(train_loader):
        optimizer.zero_grad()
        input_ids = batch["input_ids"].to(DEVICE)
        attention_mask = batch["attention_mask"].to(DEVICE)
        labels = batch["labels"].to(DEVICE)

        outputs = model(
            input_ids=input_ids,
            attention_mask=attention_mask,
            labels=labels
        )
        loss = outputs.loss
        total_loss += loss.item()
        loss.backward()
        optimizer.step()

    print(f"Epoch {epoch+1} Average Loss: {total_loss/len(train_loader):.4f}")

# ---------------------------
# Save Model
# ---------------------------
model.save_pretrained("./saved_model")
tokenizer.save_pretrained("./saved_model")
print("\n✅ Training completed and model saved in ./saved_model")