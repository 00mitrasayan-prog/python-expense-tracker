import pandas as pd
import matplotlib.pyplot as plt

# 1. Load expense data from CSV
df = pd.read_csv("expenses.csv")

# 2. Calculate total and average spending
total_spent = df["Amount"].sum()
avg_spent = df["Amount"].mean()
print(f"Total Spending: Rs. {total_spent:.2f}")
print(f"Average Expense per Transaction: Rs. {avg_spent:.2f}")

# 3. Group spending by category (highest to lowest)
category_summary = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
print("\nSpending by Category:")
print(category_summary)

# 4. Identify the highest single expense
top_expense = df.loc[df["Amount"].idxmax()]
print(f"\nHighest Single Expense: {top_expense['Description']} ({top_expense['Category']}) - Rs. {top_expense['Amount']}")

# 5. Create and save a bar chart
category_summary.plot(kind="bar", color="#1B365D", figsize=(7, 4))
plt.title("Total Expenses by Category")
plt.xlabel("Category")
plt.ylabel("Amount (INR)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("expense_chart.png")
plt.show()