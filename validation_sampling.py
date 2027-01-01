import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

df = pd.read_excel("validation_sample.xlsx")

# Exclude irrelevant and uncertain comments
df = df[~df["validation_label"].isin(["Irrelevant", "Uncertain"])]

y_true = df["validation_label"]
y_pred = df["sentiment"]

print("Number of relevant comments:", len(df))
print("\nAccuracy:", accuracy_score(y_true, y_pred))
print("\nClassification Report:")
print(classification_report(y_true, y_pred))
print("\nConfusion Matrix:")
print(confusion_matrix(y_true, y_pred, labels=["Positive", "Negative", "Neutral"]))