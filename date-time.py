import matplotlib.pyplot as plt
import pandas as pd

# Read the dataset
df = pd.read_csv("data/SampleSuperstore.csv", encoding="latin1")

#print(df.columns)
#df["Order Date"] = pd.to_datetime(df["Order Date"]) -- panda treats as dates 
#df["Month"] = df["Order Date"].dt.month -- month shows

# ==========================================
# DATE CONVERSION
# ==========================================

df["Order Date"] = pd.to_datetime(df["Order Date"])

print("\nOrder Date Data Type:")
print(df["Order Date"].dtype)

# Extract Month and year
df["Month"] = df["Order Date"].dt.month
print(df[["Order Date", "Month"]].head())

df["Year"] = df["Order Date"].dt.year
print(df[["Order Date", "Year"]].head())

#monthly sales
monthly_sales = df.groupby("Month")["Sales"].sum()
print(monthly_sales)

# ==========================================
# 4TH GRAPH MONTHLY SALES
# ==========================================

plt.figure(figsize=(12,6))

monthly_sales.plot(kind="line")

plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("images/monthly_sales.png")

plt.show()