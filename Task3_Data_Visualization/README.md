# CodeAlpha Internship – Task 3: Data Visualization

## Students Performance Visualization Dashboard

### Project Overview
This project focuses on visualizing student performance data using Python. It explores students' marks in mathematics, reading, and writing and presents meaningful insights through charts and an interactive dashboard.

### Objectives
- Visualize average scores in different subjects.
- Compare academic performance by gender.
- Analyze the impact of test preparation on student scores.
- Understand score distributions.
- Explore relationships between subject scores.
- Present insights through an interactive dashboard.

### Dataset
- **Dataset:** Students Performance Dataset
- **Total Records:** 1,000 students
- **Subjects:** Math, Reading, and Writing
- **Features:** Gender, race/ethnicity, parental level of education, lunch type, test preparation course, and subject scores.

### Technologies Used
- Python
- Pandas
- Matplotlib
- Seaborn
- Plotly
- Streamlit

### Visualizations Created
1. Average Scores by Subject
2. Gender-wise Performance
3. Lunch Type Performance
4. Score Correlation Heatmap
5. Score Distribution
6. Test Preparation Impact

### Interactive Dashboard
The project includes a Streamlit dashboard with:
- Filters for gender, test preparation, lunch type, and race/ethnicity.
- Key performance indicators.
- Interactive charts.
- Student performance data table.
- Filtered data download option.

### Dashboard Screenshots

The following screenshots show the interactive dashboard and its visualizations.

**Screenshot 1 – Dashboard Overview**

![Dashboard Screenshot 1](DashboardScreenshots1.png)

**Screenshot 2 – Gender-wise Performance**

![Dashboard Screenshot 2](DashboardScreenshots2.png)

**Screenshot 3 – Test Preparation Analysis**

![Dashboard Screenshot 3](DashboardScreenshots3.png)

**Screenshot 4 – Score Distribution**

![Dashboard Screenshot 4](DashboardScreenshots4.png)

**Screenshot 5 – Correlation Analysis**

![Dashboard Screenshot 5](DashboardScreenshots5.png)

**Screenshot 6 – Student Data Table**

![Dashboard Screenshot 6](DashboardScreenshots6.png)

**Screenshot 7 – Dashboard Additional View**

![Dashboard Screenshot 7](DashboardScreenshots7.png)

### Key Findings
- Average Math Score: 66.09
- Average Reading Score: 69.17
- Average Writing Score: 68.05
- Overall Average Score: 67.77
- Students who completed the test preparation course achieved higher average scores in all three subjects compared to students who did not complete it.

### Project Structure

```text
CodeAlpha_Data_Visualization/
│
├── StudentsPerformance.csv
├── visualization.py
├── dashboard.py
├── requirements.txt
├── README.md
│
├── DashboardScreenshots1.png
├── DashboardScreenshots2.png
├── DashboardScreenshots3.png
├── DashboardScreenshots4.png
├── DashboardScreenshots5.png
├── DashboardScreenshots6.png
├── DashboardScreenshots7.png
│
└── visualizations/
    ├── gender_performance.png
    ├── lunch_performance.png
    ├── score_correlation.png
    ├── score_distribution.png
    ├── subject_average.png
    └── test_preparation_impact.png
```

### How to Run the Project

**1. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**2. Generate visualizations**

```bash
python visualization.py
```

**3. Run the interactive dashboard**

```bash
streamlit run dashboard.py
```

### Conclusion
This project demonstrates how Python visualization libraries can be used to explore student performance, identify patterns, compare academic results, and communicate findings through an interactive dashboard.