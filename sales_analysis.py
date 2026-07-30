import matplotlib.pyplot as plt
import pandas as pd

# Read the dataset
df = pd.read_csv("data/SampleSuperstore.csv", encoding="latin1")

print("\n========== BUSINESS INSIGHTS ==========\n")

# Total Sales
total_sales = df["Sales"].sum()
print("Total Sales: $", round(total_sales, 2))

#Total profit
total_profit = df["Profit"].sum()
print("Total Profit: $", round(total_profit, 2))

#Avg sales
average_sales = df["Sales"].mean()
print("Average Sales: $", round(average_sales, 2))

#Highest sales
highest_sale = df["Sales"].max()
print("Highest Sale: $", round(highest_sale, 2))

#Lowest sales
lowest_sale = df["Sales"].min()
print("Lowest Sale: $", round(lowest_sale, 2))


# Sales by Category
print("\n========== SALES BY CATEGORY ==========\n")

category_sales = df.groupby("Category")["Sales"].sum()
print(category_sales)


# Profit by Category
print("\n========== PROFIT BY CATEGORY ==========\n")

category_profit = df.groupby("Category")["Profit"].sum()
print(category_profit)
best_category = category_sales.idxmax()
print("\nBest Selling Category:", best_category)


print("\n========== TOP 10 CUSTOMERS ==========\n")

top_customers = df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False).head(10)
print(top_customers)

# ==================
# GRAPH
# ==================

plt.figure(figsize=(8,5))

category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("images/category_sales.png")

plt.show()
