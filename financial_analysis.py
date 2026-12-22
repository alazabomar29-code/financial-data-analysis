
import pandas as pd
import matplotlib.pyplot as plt

# Sample financial data
data = {
    "Month": ["January", "February", "March", "April", "May", "June"],
    "Revenue": [15000, 18000, 16500, 21000, 23000, 25000],
    "Expenses": [10000, 12000, 11000, 14000, 15000, 16000]
}

# Create DataFrame
df = pd.DataFrame(data)

# Calculate profit
df["Profit"] = df["Revenue"] - df["Expenses"]

# Display financial data
print("Financial Data Analysis")
print(df)

# Calculate totals
print("\nTotal Revenue:", df["Revenue"].sum())
print("Total Expenses:", df["Expenses"].sum())
print("Total Profit:", df["Profit"].sum())

# Calculate profit margin
profit_margin = (df["Profit"].sum() / df["Revenue"].sum()) * 100
print("Overall Profit Margin:", round(profit_margin, 2), "%")

# Visualize revenue and expenses
plt.figure(figsize=(10, 5))
plt.plot(df["Month"], df["Revenue"], marker="o", label="Revenue")
plt.plot(df["Month"], df["Expenses"], marker="o", label="Expenses")

plt.title("Monthly Revenue vs Expenses")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("financial_analysis.png")
plt.show()

# Visualize monthly profit
plt.figure(figsize=(10, 5))
plt.bar(df["Month"], df["Profit"])
plt.title("Monthly Profit")
plt.xlabel("Month")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("monthly_profit.png")
plt.show()
