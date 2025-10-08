import pandas as pd

df = pd.read_csv("C:/Users/baibh/EXPENSE-TRACKER-V2/expenses_v2.csv")

df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

print("Data loaded successfully")

print(df.head())

print("\n---Data Summary---")
print(df.info()) 

print("\n---Numeric Summary---")
print(df.describe())

print("\nTotal spend(all categories):", df["Amount"].sum())

print("\n---Category Totals---")
print(df.groupby("Category")["Amount"].sum())

print("\n---Category Counts---")
print(df["Category"].value_counts())

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.date

print("\n---Monthly Expense Summary---")
print(df.groupby("Month")["Amount"].sum())

df.to_csv("expenses_cleaned.csv", index=False)
print("Cleaned data and stored at expenses_cleaned.csv")

df["Expense_type"] = df["Amount"].apply(lambda x: "High" if x >100 else "Low")
df.to_csv("expenses_cleaned.csv", index=False)