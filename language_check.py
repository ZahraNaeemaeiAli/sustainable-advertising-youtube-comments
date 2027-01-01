import pandas as pd

df = pd.read_excel("language_check_results.xlsx")

# Select comments not detected as English
non_english = df[df["language"] != "en"].copy()

# Save them in a separate Excel file
non_english.to_excel("non_english_review.xlsx", index=False)

print("Non-English comments for manual review:", len(non_english))
print("File saved: non_english_review.xlsx")
