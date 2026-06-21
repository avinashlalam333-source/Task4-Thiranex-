import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Load dataset
df = pd.read_csv("netflix_titles.csv")

print("Original Shape:", df.shape)

# ---------------------------
# Data Cleaning
# ---------------------------

# Remove duplicates
duplicates = df.duplicated().sum()
df.drop_duplicates(inplace=True)

# Handle missing values
missing_before = df.isnull().sum().sum()

df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Not Available")
df["country"] = df["country"].fillna("Unknown")

# Fill remaining missing values
df.fillna("Not Specified", inplace=True)

missing_after = df.isnull().sum().sum()

# Save cleaned data
df.to_csv("cleaned_netflix.csv", index=False)

# ---------------------------
# Automated Report
# ---------------------------

report = f"""
DATA CLEANING REPORT
====================

Original Rows: {len(pd.read_csv('netflix_titles.csv'))}

Final Rows: {len(df)}

Duplicates Removed: {duplicates}

Missing Values Before Cleaning: {missing_before}

Missing Values After Cleaning: {missing_after}

Columns:
{list(df.columns)}
"""

with open("reports/report.txt", "w") as file:
    file.write(report)

print("Report Generated")

# ---------------------------
# Visualizations
# ---------------------------

plt.figure(figsize=(8,5))
sns.countplot(x="type", data=df)
plt.title("Movies vs TV Shows")
plt.savefig("reports/movies_vs_tvshows.png")
plt.close()

plt.figure(figsize=(10,5))
top_countries = df["country"].value_counts().head(10)
top_countries.plot(kind="bar")
plt.title("Top 10 Countries")
plt.tight_layout()
plt.savefig("reports/top_countries.png")
plt.close()

print("Charts Generated")
print("Task Completed Successfully")