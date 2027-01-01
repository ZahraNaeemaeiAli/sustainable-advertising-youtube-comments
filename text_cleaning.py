import pandas as pd
import re

# Load English comments
df = pd.read_excel("english_comments_final.xlsx")

# Remove extra spaces
def clean_text(text):
    if pd.isna(text):
        return ""

    text = str(text)
    text = re.sub(r"\s+", " ", text)
    text = text.strip()

    return text

# Create cleaned text column
df["cleaned_text"] = df["text"].apply(clean_text)

# Save cleaned dataset
df.to_excel("english_comments_cleaned.xlsx", index=False)

print("Text cleaning completed!")
print("Total comments:", len(df))
print("Saved: english_comments_cleaned.xlsx")