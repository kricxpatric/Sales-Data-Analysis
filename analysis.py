import pandas as pd

# Read the dataset
df = pd.read_csv("data/SampleSuperstore.csv", encoding="latin1")

print("========== DATASET INFORMATION ==========\n")

# Shape
print("Shape:")
print(df.shape)

# Columns
print("\nColumns:")
print(df.columns)

# Data Types
print("\nData Types:")
print(df.dtypes)

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())