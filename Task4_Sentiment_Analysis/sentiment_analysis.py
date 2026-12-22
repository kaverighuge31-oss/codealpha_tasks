
import pandas as pd
import nltk
import matplotlib.pyplot as plt
import seaborn as sns
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from pathlib import Path

# --------------------------------------------------
# 1. DOWNLOAD VADER SENTIMENT LEXICON
# --------------------------------------------------

nltk.download("vader_lexicon")

# --------------------------------------------------
# 2. LOAD DATASET
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "reviews.csv"

df = pd.read_csv(DATA_FILE)

print("=" * 60)
print("CUSTOMER REVIEW SENTIMENT ANALYSIS")
print("=" * 60)

print("\nDataset Shape:")
print(df.shape)

print("\nFirst Five Reviews:")
print(df.head())

# --------------------------------------------------
# 3. CHECK DATASET
# --------------------------------------------------

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

df = df.dropna(subset=["Review"]).copy()
df["Review"] = df["Review"].astype(str)

# --------------------------------------------------
# 4. SENTIMENT ANALYSIS
# --------------------------------------------------

analyzer = SentimentIntensityAnalyzer()

def analyze_sentiment(review):
    scores = analyzer.polarity_scores(review)
    compound = scores["compound"]

    if compound >= 0.05:
        return "Positive"
    elif compound <= -0.05:
        return "Negative"
    else:
        return "Neutral"

df["Sentiment"] = df["Review"].apply(analyze_sentiment)

# --------------------------------------------------
# 5. DISPLAY RESULTS
# --------------------------------------------------

print("\nSentiment Analysis Results:")
print(df[["Review_ID", "Review", "Sentiment"]].to_string(index=False))

sentiment_counts = df["Sentiment"].value_counts()

print("\nSentiment Distribution:")
print(sentiment_counts)

print("\nSentiment Percentages:")
print((sentiment_counts / len(df) * 100).round(2))

# --------------------------------------------------
# 6. SAVE ANALYZED DATASET
# --------------------------------------------------

OUTPUT_FILE = BASE_DIR / "sentiment_results.csv"
df.to_csv(OUTPUT_FILE, index=False)

print("\nAnalyzed dataset saved as sentiment_results.csv")

# --------------------------------------------------
# 7. SENTIMENT DISTRIBUTION CHART
# --------------------------------------------------

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Sentiment",
    hue="Sentiment",
    order=["Positive", "Negative", "Neutral"],
    palette={
        "Positive": "green",
        "Negative": "red",
        "Neutral": "gray"
    },
    legend=False
)

plt.title("Customer Review Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")
plt.tight_layout()

plt.savefig(BASE_DIR / "sentiment_distribution.png", dpi=300)
plt.show()

print("\nSentiment analysis completed successfully!")
