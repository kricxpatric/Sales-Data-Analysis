import matplotlib.pyplot as plt
import pandas as pd

# Read the dataset
df = pd.read_csv("data/SampleSuperstore.csv", encoding="latin1")

# ==========================================
# DATA CLEANING
# ==========================================

print("\n========== DATA CLEANING ==========\n")

# Check duplicate rows
duplicates = df.duplicated().sum()
print("Duplicate Rows:", duplicates)

# Remove duplicates
df = df.drop_duplicates()
print("Dataset Shape After Removing Duplicates:", df.shape)


# ==========================================
# BUSINESS ANALYSIS
# ==========================================

print("\n========== BUSINESS SUMMARY ==========\n")

print(f"Total Sales : ${df['Sales'].sum():,.2f}")
print(f"Total Profit : ${df['Profit'].sum():,.2f}")
print(f"Average Sales : ${df['Sales'].mean():,.2f}")
print(f"Highest Sale : ${df['Sales'].max():,.2f}")
print(f"Lowest Sale : ${df['Sales'].min():,.2f}")

# ==========================================
# region best sales
# ==========================================

print("\n========== REGION HIGH SALE ==========\n")

#reion_sales=df.groupby("Category")["Region"].sum()
#print(reion_sales)
reion_sales_highest=df.groupby("Region")["Sales"].max()
print(reion_sales_highest)

high_region=reion_sales_highest.idxmax()
print(high_region)

# ==========================================
# PROFIT BY REGION
# ==========================================

print("\n========== PROFIT BY REGION ==========\n")

region_profit = df.groupby("Region")["Profit"].sum()
print("\nRegion wise profit:\n",region_profit)

print("\n========== PROFIT BY REGION ==========\n")

best_region=region_profit.idxmax()
print("BEST PROFITTABLE REGION:",best_region)


# ==========================================
# 2ND GRAPH REGION
# ==========================================

plt.figure(figsize=(8,5))

region_profit.plot(kind="bar")

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")

plt.tight_layout()

plt.savefig("images/profit_by_region.png")

plt.show()

# ==========================================
# SALES BY STATE
# ==========================================

print("\n========== SALES BY STATE ==========\n")

state_sales = df.groupby("State")["Sales"].sum().sort_values(ascending=False)
print(state_sales)

print("\n========== TOP 10 STATES ==========\n")

top_states = state_sales.head(10)
print(top_states)

# ==========================================
# 3RD GRAPH TOP 1 STATES
# ==========================================

plt.figure(figsize=(12,6))

top_states.plot(kind="bar")

plt.title("Top 10 States by Sales")
plt.xlabel("State")
plt.ylabel("Total Sales")

plt.xticks(rotation=45) #labels are tilted by 45 deg

plt.tight_layout()

plt.savefig("images/top_states_sales.png")

plt.show()

# ==========================================
# TOP 5 CUSTOMERS
# ==========================================

top_Customer=(
    df.groupby("Customer Name")["Profit"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
print("\nTOP 5 CUSTOMERS:\n",top_Customer)

