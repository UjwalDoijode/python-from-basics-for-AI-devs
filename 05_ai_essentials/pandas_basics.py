# ============================================================
# pandas_basics.py
# ------------------------------------------------------------
# Pandas is THE library for working with tabular data in Python.
# Before you can train any ML model, you need to load and clean
# your data — that's what Pandas is for.
# A DataFrame is a 2D table with labeled rows and columns.
# ============================================================

import pandas as pd    # 'pd' is the universal alias
import numpy as np

print("Pandas version:", pd.__version__)


# ============================================================
# CREATING DATAFRAMES
# ============================================================

# --- From a dictionary ---
# Each key = column name, value = list of column values.
# This is the most common way to create a small DataFrame.
data = {
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve"],
    "age":        [28, 35, 22, 31, 45],
    "role":       ["Engineer", "Manager", "Intern", "Engineer", "Director"],
    "salary":     [85000, 95000, 45000, 88000, 120000],
    "experience": [4, 10, 1, 6, 20]
}

df = pd.DataFrame(data)
print("DataFrame:")
print(df)
print(f"\nShape: {df.shape}")   # (rows, cols) — like NumPy


# --- Basic exploration (first things you always do with a dataset) ---
print("\n--- First 3 rows ---")
print(df.head(3))

print("\n--- Data types and null counts ---")
print(df.info())

print("\n--- Statistical summary ---")
print(df.describe())   # Count, mean, std, min, max, percentiles


# ============================================================
# SELECTING DATA
# ============================================================

# --- Select a single column → returns a Series ---
names = df["name"]
print(f"\nNames:\n{names.values}")

# --- Select multiple columns → returns a DataFrame ---
subset = df[["name", "role", "salary"]]
print(f"\nSubset:\n{subset}")

# --- Select rows by index ---
print(f"\nRow 0:\n{df.iloc[0]}")       # By integer position (iloc)
print(f"\nRows 1-3:\n{df.iloc[1:4]}")  # Slice of rows


# ============================================================
# FILTERING (like SQL WHERE)
# ============================================================

# --- Boolean mask filtering ---
# This is the same boolean masking concept as NumPy.
engineers = df[df["role"] == "Engineer"]
print(f"\nEngineers:\n{engineers}")

# Multiple conditions — use & (AND) and | (OR), NOT 'and'/'or'
experienced_engineers = df[(df["role"] == "Engineer") & (df["experience"] > 4)]
print(f"\nExperienced engineers:\n{experienced_engineers}")

# String filtering
senior = df[df["role"].isin(["Manager", "Director"])]
print(f"\nSenior roles:\n{senior}")


# ============================================================
# ADDING AND MODIFYING COLUMNS
# ============================================================

# --- Add a new column ---
# Salary per year of experience — a new derived column
df["salary_per_year_exp"] = df["salary"] / df["experience"]

# Classify experience level
df["level"] = pd.cut(df["experience"],
                      bins=[0, 2, 5, 15, 100],
                      labels=["Junior", "Mid", "Senior", "Principal"])

print(f"\nWith new columns:\n{df[['name', 'experience', 'level', 'salary_per_year_exp']]}")


# ============================================================
# AGGREGATION (like SQL GROUP BY)
# ============================================================

# --- Group by a column and compute statistics ---
role_stats = df.groupby("role").agg(
    avg_salary=("salary", "mean"),
    count=("name", "count"),
    avg_experience=("experience", "mean")
).round(0)

print(f"\nSalary by role:\n{role_stats}")


# ============================================================
# HANDLING MISSING DATA
# ============================================================

# --- Create a DataFrame with missing values ---
messy_data = pd.DataFrame({
    "text": ["I love Python", None, "AI is great", "Missing example", None],
    "label": ["positive", "positive", None, "neutral", "negative"],
    "score": [0.9, 0.8, 0.7, None, 0.6]
})

print(f"\nDataFrame with NaN:\n{messy_data}")
print(f"\nNull counts:\n{messy_data.isnull().sum()}")

# Drop rows where ANY column has a NaN
cleaned = messy_data.dropna()
print(f"\nAfter dropna:\n{cleaned}")

# Fill NaN with a default value (common in ML preprocessing)
filled = messy_data.fillna({"text": "UNKNOWN", "label": "neutral", "score": 0.5})
print(f"\nAfter fillna:\n{filled}")


# ============================================================
# READING AND WRITING CSV
# ============================================================

# Save to CSV
df.to_csv("/tmp/employees.csv", index=False)   # index=False skips the row numbers

# Read from CSV
loaded_df = pd.read_csv("/tmp/employees.csv")
print(f"\nLoaded from CSV, shape: {loaded_df.shape}")


# ============================================================
# REAL AI USE CASE: Dataset inspection
# ============================================================

# Simulate a text classification dataset
import random
random.seed(42)

labels = ["positive", "negative", "neutral"]
dataset = pd.DataFrame({
    "id": range(1000),
    "text_length": np.random.randint(10, 500, 1000),
    "label": [random.choice(labels) for _ in range(1000)],
    "confidence": np.random.uniform(0.5, 1.0, 1000).round(3)
})

print(f"\n--- Dataset Overview ---")
print(f"Total samples: {len(dataset)}")
print(f"\nLabel distribution:\n{dataset['label'].value_counts()}")
print(f"\nAverage text length by label:\n{dataset.groupby('label')['text_length'].mean().round(1)}")
print(f"\nLow confidence samples (< 0.6): {(dataset['confidence'] < 0.6).sum()}")
