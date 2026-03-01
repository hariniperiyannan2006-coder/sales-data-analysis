import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv("sales_data.csv.csv")

print("Dataset Loaded Successfully!\n")

# Clean column names
df.columns = df.columns.str.strip()

print("Columns in dataset:")
print(df.columns)

# -------------------------
# TOTAL SALES
# -------------------------
total_sales = df["Sales"].sum()
print("\nTotal Sales:", round(total_sales, 2))

# -------------------------
# SALES BY REGION
# -------------------------
region_sales = df.groupby("Region")["Sales"].sum()

plt.figure()
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.show()

# -------------------------
# PROFIT BY REGION
# -------------------------
region_profit = df.groupby("Region")["Profit"].sum()

plt.figure()
region_profit.plot(kind="bar")
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.show()

# -------------------------
# SALES BY CATEGORY
# -------------------------
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure()
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.show()

# -------------------------
# TOP 5 STATES BY PROFIT
# -------------------------
top_states = df.groupby("State")["Profit"].sum().sort_values(ascending=False).head(5)

plt.figure()
top_states.plot(kind="bar")
plt.title("Top 5 States by Profit")
plt.xlabel("State")
plt.ylabel("Total Profit")
plt.show()
