import torch
import torch.nn as nn
import pandas as pd
from torch.utils.data import Dataset, DataLoader
from transformers import BertConfig, BertModel
from sklearn.model_selection import train_test_split

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# -------------------------------------------------
# Load Dataset (Make sure CSV has: url,label)
# label: 0 = SAFE, 1 = UNSAFE
# -------------------------------------------------
df = pd.read_csv("data/dataset.csv")

train_texts, val_texts, train_labels, val_labels = train_test_split(
    df["url"].values,
    df["label"].values,
    test_size=0.1,
    random_state=42
)

# -------------------------------------------------
# Character Tokenizer
# -------------------------------------------------
def urlbert_tokenizer(url, max_len=50):
    vocab = {c: i+1 for i, c in enumerate(
        "abcdefghijklmnopqrstuvwxyz0123456789-._:/?=&"
    )}

    input_ids = [vocab.get(c, 0) for c in url.lower()]

    if len(input_ids) < max_len:
        input_ids += [0] * (max_len - len(input_ids))
    else:
        input_ids = input_ids[:max_len]

    attention_mask = [1 if i != 0 else 0 for i in input_ids]

    return torch.tensor(input_ids), torch.tensor(attention_mask)

# -------------------------------------------------
# Dataset Class
# -------------------------------------------------
class URLDataset(Dataset):
    def __init__(self, texts, labels):
        self.texts = texts
        self.labels = labels

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, idx):
        input_ids, attention_mask = urlbert_tokenizer(self.texts[idx])
        return input_ids, attention_mask, torch.tensor(self.labels[idx])

train_dataset = URLDataset(train_texts, train_labels)
train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)

# -------------------------------------------------
# Model
# -------------------------------------------------
config = BertConfig.from_pretrained("./bert_config/")
bert = BertModel(config)

class URLBERTClassifier(nn.Module):
    def __init__(self):
        super().__init__()
        self.bert = bert
        self.dropout = nn.Dropout(0.3)
        self.classifier = nn.Linear(config.hidden_size, 2)

    def forward(self, input_ids, attention_mask):
        outputs = self.bert(
            input_ids=input_ids,
            attention_mask=attention_mask
        )

        cls_embedding = outputs.last_hidden_state[:, 0, :]
        cls_embedding = self.dropout(cls_embedding)

        return self.classifier(cls_embedding)

model = URLBERTClassifier().to(DEVICE)

criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=2e-5)

# -------------------------------------------------
# Training Loop
# -------------------------------------------------
EPOCHS = 3

for epoch in range(EPOCHS):
    model.train()
    total_loss = 0

    for input_ids, attention_mask, labels in train_loader:
        input_ids = input_ids.to(DEVICE)
        attention_mask = attention_mask.to(DEVICE)
        labels = labels.to(DEVICE)

        optimizer.zero_grad()

        outputs = model(input_ids, attention_mask)
        loss = criterion(outputs, labels)

        loss.backward()
        optimizer.step()

        total_loss += loss.item()

    print(f"Epoch {epoch+1} Loss: {total_loss:.4f}")

# -------------------------------------------------
# SAVE FULL MODEL (VERY IMPORTANT)
# -------------------------------------------------
torch.save(model.state_dict(), "./saved_model/model.pt")
print("Model saved correctly with classifier.")