
import pandas as pd

# Load scraped data
df = pd.read_csv("books_data.csv")

print("=" * 50)
print("WEB SCRAPING DATA VERIFICATION")
print("=" * 50)

# Dataset information
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nRating Distribution:")
print(df["Rating"].value_counts().sort_index())

print("\nPrice Statistics:")
print(df["Price (£)"].describe())

print("\nFirst 10 Records:")
print(df.head(10).to_string(index=False))

print("\nVerification Completed!")
