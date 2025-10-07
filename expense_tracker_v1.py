import csv
import os
from pathlib import Path
from datetime import datetime

FILE_NAME = "expenses_v1.csv"

def ensure_file(filename=FILE_NAME):
    file = Path(filename)
    if not file.exists() or file.stat().st_size == 0:
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Item", "Amount", "Category"])

def add_expense(item, amount, category, filename=FILE_NAME):
    ensure_file(filename)
    try:
        amount = float(amount)
    except (ValueError, TypeError):
        raise ValueError("Amount must be a number.")
    with open(filename, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), item, f"{amount:.2f}", category])

def view_expenses(filename=FILE_NAME):
    if not os.path.exists(filename):
        return []
    with open(filename, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        return list(reader)

def total_by_category(category, filename=FILE_NAME):
    total = 0.0
    if not os.path.exists(filename):
        return total
    with open(filename, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("Category", "").strip().lower() == category.strip().lower():
                try:
                    total += float(row.get("Amount", 0) or 0)
                except ValueError:
                    continue
    return total

def delete_entry(index, filename=FILE_NAME):
    if not os.path.exists(filename):
        return False
    with open(filename, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    if index < 0 or index >= len(rows):
        return False
    rows.pop(index)
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)
    return True

if __name__ == "__main__":
    add_expense("Coffee", 120, "Food")
    add_expense("Bus", 35, "Travel")
    print("All rows:")
    for r in view_expenses():
        print(r)
    print("Total Food:", total_by_category("Food"))
