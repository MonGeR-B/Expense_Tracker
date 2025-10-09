import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("C:/Users/baibh/EXPENSE-TRACKER-V2/csv_analyzer/csv_analyzer/expenses_cleaned.csv")

amount = np.array(df["Amount"])
print("\nExpenses Stats:")
print("total:", np.sum(amount))
print("average:", np.mean(amount))
print("max:", np.max(amount))
print("min", np.min(amount))

monthly_totals = df.groupby("Month")["Amount"].sum()
plt.bar(monthly_totals.index, np.array(monthly_totals.values))
for i, val in enumerate(monthly_totals.values):
    plt.text(i, val + 5, f"{val:.0f}", ha="center")
plt.title("Monthly Expense Summary")
plt.xlabel("Month")
plt.ylabel("Total")
plt.savefig("expense_report.png")
plt.show()

categories = df["Category"].unique()
category_total = df.groupby("Category")["Amount"].sum()
plt.pie(category_total, labels = categories.tolist(), autopct = '%1.1f%%')
plt.title("Expense Shared by Category")
plt.savefig("expense_report_pie.png")
plt.show()

print("Expense report saved as expense_report.png")