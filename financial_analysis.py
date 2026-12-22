
import pandas as pd
import matplotlib.pyplot as plt

# Load financial data from CSV file
df = pd.read_csv("financial_data.csv")

# Calculate monthly profit
df["Profit"] = df["Revenue"] - df["Expenses"]

# Display financial analysis
print("FINANCIAL DATA ANALYSIS")
print(df)

# Calculate financial indicators
total_revenue = df["Revenue"].sum()
total_expenses = df["Expenses"].sum()
total_profit = df["Profit"].sum()

profit_margin = (total_profit / total_revenue) * 100

print("\nTotal Revenue:", total_revenue)
print("Total Expenses:", total_expenses)
print("Total Profit:", total_profit)
print("Profit Margin:", round(profit_margin, 2), "%")

# Revenue and Expenses Chart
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

# Monthly Profit Chart
plt.figure(figsize=(10, 5))
plt.bar(df["Month"], df["Profit"])
plt.title("Monthly Profit Analysis")
plt.xlabel("Month")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("monthly_profit.png")
plt.show()
