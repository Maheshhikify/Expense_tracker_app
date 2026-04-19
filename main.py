import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import os

# Create folders
os.makedirs("data", exist_ok=True)
os.makedirs("outputs", exist_ok=True)
os.makedirs("images", exist_ok=True)

# Generate Synthetic Expense Data
np.random.seed(42)

categories = ['Food', 'Travel', 'Rent', 'Shopping', 'Bills', 'Entertainment']
payments = ['Cash', 'UPI', 'Card']

dates = pd.date_range(start='2025-01-01', end='2025-12-31', freq='D')

data = []

for i in range(300):
    date = np.random.choice(dates)
    category = np.random.choice(categories)
    amount = np.random.randint(100, 5000)
    payment = np.random.choice(payments)

    data.append([date, category, amount, payment])

df = pd.DataFrame(data, columns=['Date', 'Category', 'Amount', 'Payment'])

# Save Dataset
df.to_csv("data/expenses.csv", index=False)

print("Dataset Created Successfully")
print(df.head())

# -------------------------------
# Analysis
# -------------------------------

# Category Wise Spending
cat = df.groupby('Category')['Amount'].sum().sort_values()

plt.figure(figsize=(10,5))
cat.plot(kind='barh', color='skyblue')
plt.title("Category Wise Spending")
plt.xlabel("Amount")
plt.tight_layout()
plt.savefig("images/category_spending.png")
plt.show()

# Monthly Trend
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month

monthly = df.groupby('Month')['Amount'].sum()

plt.figure(figsize=(10,5))
monthly.plot(marker='o', color='green')
plt.title("Monthly Expense Trend")
plt.ylabel("Amount")
plt.grid(True)
plt.tight_layout()
plt.savefig("images/monthly_trend.png")
plt.show()

# Pie Chart
plt.figure(figsize=(8,8))
df.groupby('Category')['Amount'].sum().plot(
    kind='pie',
    autopct='%1.1f%%'
)
plt.title("Expense Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("images/pie_chart.png")
plt.show()

# Insights
highest = cat.idxmax()
value = cat.max()

print("\nTop Spending Category:", highest)
print("Amount:", value)

# Save Summary
summary = pd.DataFrame({
    "Top Category":[highest],
    "Amount":[value]
})

summary.to_csv("outputs/summary.csv", index=False)

print("\nProject Completed Successfully")