# CodeAlpha Internship – Task 1: Web Scraping

## Books Data Collection and Analysis

### Project Overview

This project focuses on web scraping using Python to collect structured book information from [Books to Scrape](https://books.toscrape.com/), an educational website designed for web scraping practice.

The project extracts book details from multiple pages, stores the collected information in a CSV file, verifies the dataset, and presents the results through an interactive Streamlit dashboard.

### Objectives

- Extract book information from a website using web scraping.
- Collect data from multiple pages automatically.
- Store scraped information in a structured CSV file.
- Verify data quality using Pandas.
- Create an interactive dashboard to explore the collected data.

### Website Used

**Books to Scrape:** https://books.toscrape.com/

The website contains 1,000 book records across 50 pages and is intended for practicing web scraping.

### Technologies Used

- **Python** – Main programming language.
- **Requests** – To send HTTP requests and retrieve webpage content.
- **BeautifulSoup** – To parse HTML and extract book information.
- **Pandas** – To organize, process, and verify scraped data.
- **Streamlit** – To create an interactive dashboard.

### Data Collected

The scraper extracts the following five attributes:

| Column | Description |
|---|---|
| Book Title | Title of the book |
| Price (£) | Book price in pounds |
| Rating | Book rating from 1 to 5 |
| Availability | Stock availability |
| Product URL | Direct link to the book |

### Project Results

- Total books collected: **1,000**
- Total pages scraped: **50**
- Total columns: **5**
- Average book price: **£35.07**
- Average rating: **2.92 / 5**
- Missing values: **0**
- Duplicate records: **0**

### Rating Distribution

| Rating | Number of Books |
|---|---:|
| 1 Star | 226 |
| 2 Stars | 196 |
| 3 Stars | 203 |
| 4 Stars | 179 |
| 5 Stars | 196 |

### Data Verification

The collected CSV dataset was checked using Pandas.

The verification process included:

- Dataset dimensions.
- Column names and data types.
- Missing value detection.
- Duplicate record detection.
- Rating distribution.
- Price statistics.
- Preview of the first 10 records.

The dataset contains 1,000 records with no missing values or duplicate records.

### Interactive Dashboard

An interactive dashboard was developed using Streamlit.

Dashboard features:

- Total books collected.
- Average book price.
- Average book rating.
- In-stock book count.
- Search books by title.
- Filter books by rating.
- Filter books by price range.
- Filter books by availability.
- Book rating distribution chart.
- Book price distribution chart.
- Average price by rating chart.
- Display scraped book records.
- Download filtered data as CSV.

### Project Structure

```text
CodeAlpha_Web_Scraping/
│
├── .gitignore
├── scraper.py
├── check_data.py
├── dashboard.py
├── books_data.csv
├── requirements.txt
└── README.md
```

### Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Navigate to the project directory**

```bash
cd CodeAlpha_Web_Scraping
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

Windows PowerShell:

```powershell
.venv\Scripts\Activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

### How to Run the Project

**Step 1: Run the web scraper**

```bash
python scraper.py
```

This collects book information and generates `books_data.csv`.

**Step 2: Verify the collected dataset**

```bash
python check_data.py
```

**Step 3: Launch the interactive dashboard**

```bash
streamlit run dashboard.py
```

The dashboard will open in your web browser, usually at:

```text
http://localhost:8501
```

### Conclusion

This project demonstrates how Python web scraping can be used to collect information from multiple webpages and convert it into structured data.

Using Requests and BeautifulSoup, 1,000 book records were successfully collected from 50 pages. Pandas was used to verify the dataset, and Streamlit was used to develop an interactive dashboard for data exploration.

The project provided practical experience in web scraping, data collection, data validation, and dashboard development.

---

**Internship:** CodeAlpha  
**Domain:** Data Analytics  
**Task:** Task 1 – Web Scraping