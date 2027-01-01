import pandas as pd

# Read the working dataset
df = pd.read_excel("youtube_comments_working.xlsx")

print("DATA QUALITY CHECK")
print("------------------")

# Total records
print("Total records:", len(df))

# Duplicate comment IDs
print("Duplicate comment IDs:", df["comment_id"].duplicated().sum())

# Empty comment texts
empty_text = df["text"].fillna("").astype(str).str.strip().eq("").sum()
print("Empty comment texts:", empty_text)

# Records by video
print("\nRecords by video:")
print(df.groupby("video_id").size())

# Comment types
print("\nComment types:")
print(df["comment_type"].value_counts(dropna=False))
# Show duplicate comment records
duplicates = df[df["comment_id"].duplicated(keep=False)].copy()

duplicates["video_link"] = (
    "https://www.youtube.com/watch?v=" + duplicates["video_id"]
)

print("\nDUPLICATE RECORDS:")
print(duplicates[
    ["video_id", "video_link", "comment_id",
     "comment_type", "author", "text"]
].to_string(index=False))
print("\nDUPLICATE ID COUNTS:")
print(
    df["comment_id"]
    .value_counts()
    .loc[lambda x: x > 1]
)