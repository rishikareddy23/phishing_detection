import pandas as pd

# Load your final dataset
df = pd.read_csv("data/dataset.csv")

# Show how many URLs are labeled 0 (safe) and 1 (malicious)
print("Label distribution:")
print(df["label"].value_counts())