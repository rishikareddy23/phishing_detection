# import pandas as pd

# # Load all CSV files
# df1 = pd.read_csv(r"C:\phishing github\URLBERT\advertising.csv")
# df2 = pd.read_csv(r"C:\phishing github\URLBERT\whiteurl.csv")
# df3 = pd.read_csv(r"C:\phishing github\URLBERT\grambedding\Test.csv")
# df4 = pd.read_csv(r"C:\phishing github\URLBERT\grambedding\Train.csv")
# df5 = pd.read_csv(r"C:\phishing github\URLBERT\Multiple\URL Classification.csv")
# df6 = pd.read_csv(r"C:\phishing github\URLBERT\Multiple\webType.csv")


# # Combine them
# df = pd.concat([df1,df2,df3,df4,df5,df6], ignore_index=True)

# # Save as single dataset
# df.to_csv("dataset.csv", index=False)

# print("Merged successfully!")
# print("Total samples:", df.shape)





# import pandas as pd
# import os

# print("Loading datasets safely...")

# # -----------------------------
# # Safe CSV Loader Function
# # -----------------------------
# def safe_read_csv(path):
#     try:
#         df = pd.read_csv(
#             path,
#             engine="python",
#             on_bad_lines="skip",
#             header=None
#         )
#         print(f"Loaded: {path} | Rows: {len(df)}")
#         return df
#     except Exception as e:
#         print(f"Failed loading {path}: {e}")
#         return pd.DataFrame()


# # -----------------------------
# # Load All CSV Files Safely
# # -----------------------------

# df1 = safe_read_csv("advertising.csv")
# df2 = safe_read_csv("whiteurl.csv")
# df3 = safe_read_csv("grambedding/Test.csv")
# df4 = safe_read_csv("grambedding/Train.csv")
# df5 = safe_read_csv("Multiple/URL Classification.csv")
# df6 = safe_read_csv("Multiple/webType.csv")

# # -----------------------------
# # Combine All
# # -----------------------------

# all_dfs = [df1, df2, df3, df4, df5, df6]
# df = pd.concat(all_dfs, ignore_index=True)

# # -----------------------------
# # Clean Data
# # -----------------------------

# # Keep only first column (URL column usually)
# df = df.iloc[:, 0]

# df = df.dropna()
# df = df.drop_duplicates()

# df = pd.DataFrame(df, columns=["url"])

# # -----------------------------
# # Save Clean Dataset
# # -----------------------------

# df.to_csv("dataset.csv", index=False)

# print("\n✅ Merged successfully!")
# print("Total clean samples:", len(df))












import pandas as pd

print("Loading datasets properly...\n")

# -----------------------------
# Smart CSV Loader
# -----------------------------
def smart_load(path):
    try:
        df = pd.read_csv(
            path,
            engine="python",
            on_bad_lines="skip"
        )
        print(f"Loaded: {path} | Shape: {df.shape}")
        return df
    except Exception as e:
        print(f"Failed loading {path}: {e}")
        return pd.DataFrame()


# -----------------------------
# Load All Files
# -----------------------------
df1 = smart_load("data/advertising.csv")
df2 = smart_load("data/whiteurl.csv")
df3 = smart_load("data/grambedding/Test.csv")
df4 = smart_load("data/grambedding/Train.csv")
df5 = smart_load("data/Multiple/URL Classification.csv")
df6 = smart_load("data/Multiple/webType.csv")

all_dfs = [df1, df2, df3, df4, df5, df6]

cleaned_data = []

# -----------------------------
# Extract URL + Label
# -----------------------------
for df in all_dfs:

    if df.empty:
        continue

    df.columns = [str(c).lower() for c in df.columns]

    # -----------------------------
    # Case 1: Only one column (like whiteurl.csv)
    # Treat as SAFE URLs
    # -----------------------------
    if df.shape[1] == 1:
        temp = df.copy()
        temp.columns = ["url"]
        temp["label"] = 0   # safe
        cleaned_data.append(temp)
        continue

    # -----------------------------
    # Find URL column
    # -----------------------------
    url_col = None
    for col in df.columns:
        if "url" in col:
            url_col = col
            break

    if url_col is None:
        continue

    # -----------------------------
    # Find label column
    # -----------------------------
    label_col = None
    for col in df.columns:
        if "label" in col or "type" in col or "class" in col:
            label_col = col
            break

    if label_col is None:
        continue

    temp = df[[url_col, label_col]].copy()
    temp.columns = ["url", "label"]

    cleaned_data.append(temp)


# -----------------------------
# Merge Everything
# -----------------------------
if cleaned_data:

    final_df = pd.concat(cleaned_data, ignore_index=True)

    final_df = final_df.dropna()
    final_df = final_df.drop_duplicates()

    # -----------------------------
    # Convert Labels to Binary
    # -----------------------------
    final_df["label"] = final_df["label"].astype(str).str.lower()

    final_df["label"] = final_df["label"].apply(
        lambda x: 1 if "malicious" in x or "phish" in x else 0
    )

    final_df.to_csv("data/dataset.csv", index=False)

    print("\n✅ Final dataset created successfully!")
    print("Total samples:", len(final_df))
    print("\nLabel distribution:")
    print(final_df["label"].value_counts())

else:
    print("❌ No valid labeled datasets found.")