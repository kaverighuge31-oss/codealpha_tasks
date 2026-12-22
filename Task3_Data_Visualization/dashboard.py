
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Students Performance Visualization",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "StudentsPerformance.csv"

# --------------------------------------------------
# 2. LOAD DATASET
# --------------------------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_FILE)
    data.columns = data.columns.str.strip()

    score_columns = [
        "math score",
        "reading score",
        "writing score"
    ]

    data["Average Score"] = data[score_columns].mean(axis=1)
    return data

df = load_data()

# --------------------------------------------------
# 3. DASHBOARD TITLE
# --------------------------------------------------

st.title("📊 Students Performance Visualization Dashboard")

st.write(
    "Explore student performance, compare subject scores, "
    "and understand the impact of different factors."
)

st.divider()

# --------------------------------------------------
# 4. SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

gender_options = st.sidebar.multiselect(
    "Select Gender",
    options=sorted(df["gender"].unique()),
    default=sorted(df["gender"].unique())
)

preparation_options = st.sidebar.multiselect(
    "Test Preparation",
    options=sorted(df["test preparation course"].unique()),
    default=sorted(df["test preparation course"].unique())
)

lunch_options = st.sidebar.multiselect(
    "Lunch Type",
    options=sorted(df["lunch"].unique()),
    default=sorted(df["lunch"].unique())
)

group_options = st.sidebar.multiselect(
    "Race / Ethnicity",
    options=sorted(df["race/ethnicity"].unique()),
    default=sorted(df["race/ethnicity"].unique())
)

# --------------------------------------------------
# 5. APPLY FILTERS
# --------------------------------------------------

filtered_df = df[
    (df["gender"].isin(gender_options)) &
    (df["test preparation course"].isin(preparation_options)) &
    (df["lunch"].isin(lunch_options)) &
    (df["race/ethnicity"].isin(group_options))
]

# --------------------------------------------------
# 6. KEY PERFORMANCE INDICATORS
# --------------------------------------------------

st.subheader("📌 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Students", len(filtered_df))

with col2:
    overall_average = (
        filtered_df["Average Score"].mean()
        if not filtered_df.empty else 0
    )
    st.metric("Overall Average", f"{overall_average:.2f}/100")

with col3:
    highest_score = (
        filtered_df["Average Score"].max()
        if not filtered_df.empty else 0
    )
    st.metric("Highest Average", f"{highest_score:.2f}/100")

with col4:
    pass_rate = (
        (
            (filtered_df["math score"] >= 40) &
            (filtered_df["reading score"] >= 40) &
            (filtered_df["writing score"] >= 40)
        ).mean() * 100
        if not filtered_df.empty else 0
    )
    st.metric("Pass Rate", f"{pass_rate:.1f}%")

st.divider()

# --------------------------------------------------
# 7. SUBJECT-WISE AVERAGE SCORES
# --------------------------------------------------

st.subheader("📚 Average Scores by Subject")

score_columns = [
    "math score",
    "reading score",
    "writing score"
]

if not filtered_df.empty:

    subject_averages = (
        filtered_df[score_columns]
        .mean()
        .reset_index()
    )

    subject_averages.columns = ["Subject", "Average Score"]

    fig1 = px.bar(
        subject_averages,
        x="Subject",
        y="Average Score",
        color="Subject",
        text_auto=".2f",
        title="Average Student Scores by Subject"
    )

    fig1.update_layout(yaxis_range=[0, 100])
    st.plotly_chart(fig1, width="stretch")

    # --------------------------------------------------
    # 8. GENDER-WISE PERFORMANCE
    # --------------------------------------------------

    st.subheader("👥 Gender-wise Performance")

    gender_data = (
        filtered_df.groupby("gender")[score_columns]
        .mean()
        .reset_index()
        .melt(
            id_vars="gender",
            var_name="Subject",
            value_name="Average Score"
        )
    )

    fig2 = px.bar(
        gender_data,
        x="gender",
        y="Average Score",
        color="Subject",
        barmode="group",
        text_auto=".2f",
        title="Gender-wise Subject Performance"
    )

    fig2.update_layout(yaxis_range=[0, 100])
    st.plotly_chart(fig2, width="stretch")

    # --------------------------------------------------
    # 9. TEST PREPARATION ANALYSIS
    # --------------------------------------------------

    st.subheader("📝 Test Preparation Analysis")

    preparation_data = (
        filtered_df.groupby("test preparation course")[score_columns]
        .mean()
        .reset_index()
        .melt(
            id_vars="test preparation course",
            var_name="Subject",
            value_name="Average Score"
        )
    )

    fig3 = px.bar(
        preparation_data,
        x="test preparation course",
        y="Average Score",
        color="Subject",
        barmode="group",
        text_auto=".2f",
        title="Impact of Test Preparation on Scores"
    )

    fig3.update_layout(yaxis_range=[0, 100])
    st.plotly_chart(fig3, width="stretch")

    # --------------------------------------------------
    # 10. SCORE DISTRIBUTION
    # --------------------------------------------------

    st.subheader("📈 Score Distribution")

    selected_subject = st.selectbox(
        "Choose Subject",
        score_columns
    )

    fig4 = px.histogram(
        filtered_df,
        x=selected_subject,
        nbins=20,
        title=f"Distribution of {selected_subject.title()}",
        marginal="box"
    )

    st.plotly_chart(fig4, width="stretch")

    # --------------------------------------------------
    # 11. CORRELATION HEATMAP
    # --------------------------------------------------

    st.subheader("🔗 Subject Score Correlation")

    correlation = filtered_df[score_columns].corr()

    fig5 = px.imshow(
        correlation,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        title="Correlation Between Subject Scores"
    )

    st.plotly_chart(fig5, width="stretch")

    # --------------------------------------------------
    # 12. STUDENT DATA TABLE
    # --------------------------------------------------

    st.subheader("📋 Student Performance Records")

    st.dataframe(filtered_df, width="stretch")

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Dataset",
        data=csv_data,
        file_name="students_performance_filtered.csv",
        mime="text/csv"
    )

else:
    st.warning("No student records match the selected filters.")

# --------------------------------------------------
# 13. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "CodeAlpha Internship | Task 3 – Data Visualization | "
    "Developed using Python, Pandas, Plotly and Streamlit"
)
