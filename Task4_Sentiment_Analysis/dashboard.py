
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Sentiment Analysis Dashboard",
    page_icon="😊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "sentiment_results.csv"

# --------------------------------------------------
# LOAD DATASET
# --------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)

df = load_data()

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("Dashboard Filters")

products = sorted(df["Product"].dropna().unique())

selected_products = st.sidebar.multiselect(
    "Select Products",
    products,
    default=products
)

sentiments = ["Positive", "Negative", "Neutral"]

selected_sentiments = st.sidebar.multiselect(
    "Select Sentiments",
    sentiments,
    default=sentiments
)

search_text = st.sidebar.text_input(
    "Search Reviews"
)

filtered_df = df[
    (df["Product"].isin(selected_products)) &
    (df["Sentiment"].isin(selected_sentiments))
]

if search_text:
    filtered_df = filtered_df[
        filtered_df["Review"].str.contains(
            search_text,
            case=False,
            na=False
        )
    ]

# --------------------------------------------------
# DASHBOARD TITLE
# --------------------------------------------------

st.title("Customer Review Sentiment Analysis")
st.write(
    "Explore customer opinions and understand product "
    "satisfaction through sentiment analysis."
)

st.divider()

# --------------------------------------------------
# KEY PERFORMANCE INDICATORS
# --------------------------------------------------

total_reviews = len(filtered_df)

positive = (filtered_df["Sentiment"] == "Positive").sum()
negative = (filtered_df["Sentiment"] == "Negative").sum()
neutral = (filtered_df["Sentiment"] == "Neutral").sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Reviews", total_reviews)
col2.metric("Positive Reviews", positive)
col3.metric("Negative Reviews", negative)
col4.metric("Neutral Reviews", neutral)

st.divider()

# --------------------------------------------------
# SENTIMENT DISTRIBUTION
# --------------------------------------------------

st.subheader("Sentiment Distribution")

if not filtered_df.empty:

    sentiment_counts = (
        filtered_df["Sentiment"]
        .value_counts()
        .reindex(sentiments, fill_value=0)
    )

    col1, col2 = st.columns(2)

    with col1:
        fig, ax = plt.subplots(figsize=(7, 5))

        ax.bar(
            sentiment_counts.index,
            sentiment_counts.values,
            color=["green", "red", "gray"]
        )

        ax.set_title("Number of Reviews by Sentiment")
        ax.set_xlabel("Sentiment")
        ax.set_ylabel("Number of Reviews")

        st.pyplot(fig)
        plt.close(fig)

    with col2:
        fig, ax = plt.subplots(figsize=(7, 5))

        nonzero_counts = sentiment_counts[
            sentiment_counts > 0
        ]

        ax.pie(
            nonzero_counts.values,
            labels=nonzero_counts.index,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title("Sentiment Percentage")

        st.pyplot(fig)
        plt.close(fig)

    # --------------------------------------------------
    # PRODUCT-WISE SENTIMENT
    # --------------------------------------------------

    st.subheader("Product-wise Sentiment Analysis")

    product_sentiment = pd.crosstab(
        filtered_df["Product"],
        filtered_df["Sentiment"]
    ).reindex(columns=sentiments, fill_value=0)

    st.dataframe(product_sentiment, use_container_width=True)

    fig, ax = plt.subplots(figsize=(10, 5))

    product_sentiment.plot(
        kind="bar",
        stacked=True,
        ax=ax,
        color=["green", "red", "gray"]
    )

    ax.set_title("Sentiment by Product")
    ax.set_xlabel("Product")
    ax.set_ylabel("Number of Reviews")
    ax.tick_params(axis="x", rotation=0)

    st.pyplot(fig)
    plt.close(fig)

    # --------------------------------------------------
    # WORD CLOUD
    # --------------------------------------------------

    st.subheader("Customer Review Word Cloud")

    all_reviews = " ".join(filtered_df["Review"].astype(str))

    wordcloud = WordCloud(
        width=1000,
        height=400,
        background_color="white",
        colormap="viridis"
    ).generate(all_reviews)

    fig, ax = plt.subplots(figsize=(12, 5))

    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")

    st.pyplot(fig)
    plt.close(fig)

    # --------------------------------------------------
    # REVIEW DATA TABLE
    # --------------------------------------------------

    st.subheader("Customer Reviews")

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    # --------------------------------------------------
    # DOWNLOAD RESULTS
    # --------------------------------------------------

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Reviews CSV",
        data=csv,
        file_name="filtered_sentiment_results.csv",
        mime="text/csv"
    )

else:
    st.warning("No reviews found for the selected filters.")

st.divider()

st.caption("CodeAlpha Internship – Task 4: Sentiment Analysis")
