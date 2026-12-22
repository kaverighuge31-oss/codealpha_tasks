
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# --------------------------------------------------
# 1. LOAD DATASET
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "StudentsPerformance.csv"
OUTPUT_DIR = BASE_DIR / "visualizations"

OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)

# --------------------------------------------------
# 2. DATA PREPARATION
# --------------------------------------------------

df.columns = df.columns.str.strip()

score_columns = [
    "math score",
    "reading score",
    "writing score"
]

df["Average Score"] = df[score_columns].mean(axis=1)

sns.set_theme(style="whitegrid")

print("=" * 60)
print("CODEALPHA - DATA VISUALIZATION PROJECT")
print("=" * 60)

print("\nDataset Shape:", df.shape)
print("\nAverage Subject Scores:")
print(df[score_columns].mean().round(2))

# --------------------------------------------------
# 3. SUBJECT-WISE AVERAGE SCORE
# --------------------------------------------------

subject_averages = df[score_columns].mean()

plt.figure(figsize=(9, 5))
ax = sns.barplot(
    x=subject_averages.index,
    y=subject_averages.values
)

plt.title("Average Score by Subject", fontsize=15)
plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.ylim(0, 100)

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "subject_average.png", dpi=300)
plt.close()

# --------------------------------------------------
# 4. GENDER-WISE PERFORMANCE
# --------------------------------------------------

gender_scores = df.groupby("gender")[score_columns].mean()

gender_scores.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Gender-wise Student Performance", fontsize=15)
plt.xlabel("Gender")
plt.ylabel("Average Score")
plt.ylim(0, 100)
plt.xticks(rotation=0)
plt.legend(title="Subjects")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "gender_performance.png", dpi=300)
plt.close()

# --------------------------------------------------
# 5. TEST PREPARATION IMPACT
# --------------------------------------------------

prep_scores = df.groupby(
    "test preparation course"
)[score_columns].mean()

prep_scores.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Impact of Test Preparation on Scores", fontsize=15)
plt.xlabel("Test Preparation")
plt.ylabel("Average Score")
plt.ylim(0, 100)
plt.xticks(rotation=0)
plt.legend(title="Subjects")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "test_preparation_impact.png", dpi=300)
plt.close()

# --------------------------------------------------
# 6. SCORE DISTRIBUTION
# --------------------------------------------------

plt.figure(figsize=(10, 6))

for column in score_columns:
    sns.histplot(
        df[column],
        bins=20,
        kde=True,
        label=column.title(),
        alpha=0.35
    )

plt.title("Distribution of Student Scores", fontsize=15)
plt.xlabel("Score")
plt.ylabel("Number of Students")
plt.legend()
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "score_distribution.png", dpi=300)
plt.close()

# --------------------------------------------------
# 7. SUBJECT SCORE CORRELATION
# --------------------------------------------------

plt.figure(figsize=(8, 6))

correlation = df[score_columns].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Between Subject Scores", fontsize=15)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "score_correlation.png", dpi=300)
plt.close()

# --------------------------------------------------
# 8. OVERALL PERFORMANCE BY LUNCH TYPE
# --------------------------------------------------

lunch_scores = df.groupby("lunch")["Average Score"].mean()

plt.figure(figsize=(8, 5))

ax = sns.barplot(
    x=lunch_scores.index,
    y=lunch_scores.values
)

plt.title("Average Performance by Lunch Type", fontsize=15)
plt.xlabel("Lunch Type")
plt.ylabel("Average Score")
plt.ylim(0, 100)

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "lunch_performance.png", dpi=300)
plt.close()

# --------------------------------------------------
# 9. COMPLETION MESSAGE
# --------------------------------------------------

print("\n" + "=" * 60)
print("VISUALIZATION PROJECT COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nTotal Visualizations Created: 6")
print("Output Folder:", OUTPUT_DIR)

print("\nGenerated Files:")

for file in sorted(OUTPUT_DIR.glob("*.png")):
    print("-", file.name)

print("\nAll charts saved successfully!")
