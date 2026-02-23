import pandas as pd
import matplotlib.pyplot as plt

# Load Data
df = pd.read_csv("sales_data001.csv")

# Clean column names
df.columns = df.columns.str.strip()

# Convert Date column
df["Data"] = pd.to_datetime(df["Data"])
df["Month"] = df["Data"].dt.month

# ===== KPIs =====
total_revenue = df["Revenue"].sum()
total_profit = df["Profit"].sum()


print("Total Revenue:", total_revenue)
print("Total Profit:", total_profit)


# ===== Create Subplots =====
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("HP Sales Dashboard", fontsize=16)

# 1️⃣ Monthly Revenue Trend
df.groupby("Month")["Revenue"].sum().plot(
    kind="line", ax=axes[0, 0], marker="o"
)
axes[0, 0].set_title("Monthly Revenue Trend")

# 2️⃣ Revenue by Product
df.groupby("Product")["Revenue"].sum().plot(
    kind="bar", ax=axes[0, 1]
)
axes[0, 1].set_title("Revenue by Product")
df.groupby("Region")["Units"].sum().plot(
    kind="bar",ax=axes[1, 0]
)
axes[1,0].set_title("Units by region")

# 4️⃣ Store Type Share
df["Store_Type"].value_counts().plot(
    kind="pie", autopct="%1.1f%%", ax=axes[1, 1]
)
axes[1, 1].set_title("Store Type Share")
axes[1, 1].set_ylabel("")

plt.tight_layout()
plt.show()