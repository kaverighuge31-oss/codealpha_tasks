
import streamlit as st
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Books Scraping Dashboard",
    page_icon="📚",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATASET
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "books_data.csv"


@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)


df = load_data()

# --------------------------------------------------
# DASHBOARD TITLE
# --------------------------------------------------

st.title("📚 Books Scraping Dashboard")

st.markdown(
    "Explore book prices, ratings, and availability "
    "collected using Python Web Scraping."
)

st.divider()

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("🔎 Dashboard Filters")

search_text = st.sidebar.text_input(
    "Search Book Title"
)

selected_ratings = st.sidebar.multiselect(
    "Select Rating",
    options=sorted(df["Rating"].unique()),
    default=sorted(df["Rating"].unique())
)

min_price = float(df["Price (£)"].min())
max_price = float(df["Price (£)"].max())

price_range = st.sidebar.slider(
    "Select Price Range (£)",
    min_value=min_price,
    max_value=max_price,
    value=(min_price, max_price)
)

availability_options = sorted(df["Availability"].unique())

selected_availability = st.sidebar.multiselect(
    "Availability",
    options=availability_options,
    default=availability_options
)

# --------------------------------------------------
# APPLY FILTERS
# --------------------------------------------------

filtered_df = df[
    (df["Rating"].isin(selected_ratings)) &
    (df["Price (£)"].between(price_range[0], price_range[1])) &
    (df["Availability"].isin(selected_availability))
]

if search_text:
    filtered_df = filtered_df[
        filtered_df["Book Title"].str.contains(
            search_text,
            case=False,
            na=False
        )
    ]

# --------------------------------------------------
# KEY PERFORMANCE INDICATORS
# --------------------------------------------------

st.subheader("📊 Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Books",
    f"{len(filtered_df):,}"
)

col2.metric(
    "Average Price",
    f"£{filtered_df['Price (£)'].mean():.2f}"
    if not filtered_df.empty else "N/A"
)

col3.metric(
    "Average Rating",
    f"{filtered_df['Rating'].mean():.2f}/5"
    if not filtered_df.empty else "N/A"
)

col4.metric(
    "In Stock",
    f"{(filtered_df['Availability'].str.contains('In stock', case=False)).sum():,}"
)

st.divider()

# --------------------------------------------------
# CHARTS
# --------------------------------------------------

if not filtered_df.empty:

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("⭐ Book Rating Distribution")

        rating_counts = (
            filtered_df["Rating"]
            .value_counts()
            .sort_index()
        )

        st.bar_chart(rating_counts)

    with col2:
        st.subheader("💰 Book Price Distribution")

        price_bins = pd.cut(
            filtered_df["Price (£)"],
            bins=10
        )

        price_counts = (
            price_bins.value_counts()
            .sort_index()
        )

        price_counts.index = price_counts.index.astype(str)

        st.bar_chart(price_counts)

    st.divider()

    st.subheader("📈 Average Price by Rating")

    average_price = (
        filtered_df.groupby("Rating")["Price (£)"]
        .mean()
        .round(2)
    )

    st.bar_chart(average_price)

    st.divider()

    # --------------------------------------------------
    # DATA TABLE
    # --------------------------------------------------

    st.subheader("📖 Scraped Books Data")

    st.caption(
        f"Displaying {len(filtered_df):,} matching records."
    )

    st.dataframe(
        filtered_df,
        width="stretch",
        hide_index=True
    )

    # --------------------------------------------------
    # DOWNLOAD FILTERED DATA
    # --------------------------------------------------

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="⬇️ Download Filtered Data",
        data=csv_data,
        file_name="filtered_books_data.csv",
        mime="text/csv"
    )

else:
    st.warning("No books match the selected filters.")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "CodeAlpha Internship | Task 1: Web Scraping | "
    "Developed using Python, BeautifulSoup, Pandas and Streamlit"
)
