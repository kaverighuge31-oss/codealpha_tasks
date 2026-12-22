# CodeAlpha Internship – Task 4: Sentiment Analysis

## Customer Review Sentiment Analysis

### Project Overview

This project performs sentiment analysis on customer product reviews using Python and Natural Language Processing (NLP).

The project classifies customer reviews into three categories:

- Positive
- Negative
- Neutral

An interactive Streamlit dashboard is developed to explore customer opinions, visualize sentiment distribution, and compare product-wise feedback.

### Objectives

- Analyze customer product reviews.
- Identify positive, negative, and neutral opinions.
- Understand customer satisfaction patterns.
- Visualize sentiment distribution.
- Compare sentiment across different products.
- Build an interactive Streamlit dashboard.
- Generate a word cloud from customer reviews.

### Dataset

The project uses a sample dataset containing **30 customer reviews** across four product categories:

- Mobile Phone
- Laptop
- Headphones
- Smart Watch

Dataset columns:

- Review_ID
- Product
- Review

The `Sentiment` column is generated during sentiment analysis.

**Note:** This is a small sample dataset created for educational and internship purposes. The results represent these 30 sample reviews only.

### Technologies Used

- Python
- Pandas
- NLTK
- VADER Sentiment Analyzer
- Matplotlib
- Seaborn
- WordCloud
- Streamlit

### Sentiment Analysis Method

The VADER (Valence Aware Dictionary and sEntiment Reasoner) SentimentIntensityAnalyzer from NLTK is used to calculate sentiment scores.

The compound score is used to classify each review according to the following rules:

- Compound score >= 0.05: Positive
- Compound score <= -0.05: Negative
- Otherwise: Neutral

The VADER sentiment lexicon is downloaded automatically when the analysis program runs for the first time.

### Data Cleaning and Verification

The project performs basic dataset checks:

- Checks missing values.
- Checks duplicate records.
- Removes records with missing review text.
- Analyzes customer reviews using VADER.

### Key Results

**Total Reviews: 30**

| Sentiment | Reviews | Percentage |
|---|---:|---:|
| Positive | 13 | 43.33% |
| Negative | 10 | 33.33% |
| Neutral | 7 | 23.33% |
| **Total** | **30** | **100%** |

The analysis shows that positive reviews represent the largest share of the sample dataset, followed by negative and neutral reviews.

### Dashboard Features

The interactive Streamlit dashboard includes:

- Total review count.
- Positive review count.
- Negative review count.
- Neutral review count.
- Product selection filters.
- Sentiment selection filters.
- Customer review search.
- Sentiment distribution bar chart.
- Sentiment percentage pie chart.
- Product-wise sentiment analysis.
- Customer review word cloud.
- Customer review data table.
- Download filtered reviews as CSV.

### Dashboard Screenshots

The following screenshots demonstrate the interactive dashboard and its features.

1. Dashboard Overview

![Dashboard Overview](DashboardScreenshot1.png)

2. Sentiment Distribution

![Sentiment Distribution](DashboardScreenshot2.png)
3. Product-wise Sentiment Analysis

![Product-wise Sentiment Analysis](DashboardScreenshot3.png)

4. Customer Review Word Cloud

![Customer Review Word Cloud](DashboardScreenshot4.png)

5. Customer Reviews

![Customer Reviews](DashboardScreenshot5.png)

6. Dashboard Filters

![Dashboard Filters](DashboardScreenshot6.png)

### Project Structure

```text
CodeAlpha_Sentiment_Analysis/
│
├── reviews.csv
├── sentiment_analysis.py
├── sentiment_results.csv
├── sentiment_distribution.png
├── dashboard.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── DashboardScreenshot1.png
├── DashboardScreenshot2.png
├── DashboardScreenshot3.png
├── DashboardScreenshot4.png
├── DashboardScreenshot5.png
└── DashboardScreenshot6.png
```

**Note:** The `.venv/` virtual environment and `__pycache__/` temporary files are excluded from GitHub using `.gitignore`.

### How to Run the Project

#### 1. Clone or Download the Repository

Download the repository and open the project folder in VS Code.

#### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

#### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

#### 4. Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

#### 5. Run Sentiment Analysis

```bash
python sentiment_analysis.py
```

This generates:

- `sentiment_results.csv`
- `sentiment_distribution.png`

The program also downloads the VADER sentiment lexicon if it is not already available.

#### 6. Launch the Interactive Dashboard

```bash
streamlit run dashboard.py
```

The dashboard will open in your web browser.

### Conclusion

This project demonstrates how Natural Language Processing can be used to understand customer opinions from product reviews.

Using Python and the VADER sentiment analyzer, customer reviews are classified into positive, negative, and neutral categories.

The interactive Streamlit dashboard provides visual insights into customer feedback through charts, product-wise comparisons, word clouds, and review filters.

This project helped demonstrate practical skills in Python programming, data analysis, NLP, data visualization, and dashboard development.

**CodeAlpha Internship – December 2026**