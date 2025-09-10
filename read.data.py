import pandas as pd

# Load CSV
df = pd.read_csv("D:\ML.WEBDEVNEW\ml\data.csv")

# Inspect
print("First 5 rows:\n", df.head())
print("\nLast 5 rows:\n", df.tail())
print("\nShape of data:", df.shape)
print("\nColumns:", df.columns)
print("\nInfo:")
print(df.info())
print("\nSummary statistics:\n", df.describe())
print("\nMissing values:\n", df.isnull().sum())