import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Load cleaned comments
df = pd.read_excel("english_comments_cleaned.xlsx")

# Initialize VADER
analyzer = SentimentIntensityAnalyzer()

# Analyse sentiment
def analyse_sentiment(text):
    scores = analyzer.polarity_scores(str(text))
    return pd.Series({
        "negative": scores["neg"],
        "neutral": scores["neu"],
        "positive": scores["pos"],
        "compound": scores["compound"]
    })

# Apply sentiment analysis
df[["negative", "neutral", "positive", "compound"]] = (
    df["cleaned_text"].apply(analyse_sentiment)
)

# Classify sentiment
def classify_sentiment(score):
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"

df["sentiment"] = df["compound"].apply(classify_sentiment)

# Save results
df.to_excel("sentiment_analysis_results.xlsx", index=False)

# Display results
print("Sentiment analysis completed!")
print("\nSentiment distribution:")
print(df["sentiment"].value_counts())

print("\nSaved: sentiment_analysis_results.xlsx")