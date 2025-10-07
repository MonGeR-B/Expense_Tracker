import csv
from pathlib import Path
from datetime import datetime

class ExpenseTracker:
    def __init__(self, filename="expenses_v2.csv"):
        self.file = Path(filename)
        self._ensure_file()

    def _ensure_file(self):
        if not self.file.exists() or self.file.stat().st_size == 0:
            with open(self.file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Date", "Item", "Amount", "Category"])

    def add(self, item, amount, category):
        try:
            amount = float(amount)
        except (ValueError, TypeError):
            raise ValueError("Amount must be numeric.")
        with open(self.file, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), item, f"{amount:.2f}", category])

    def view(self, as_dict=False):
        with open(self.file, "r", encoding="utf-8") as f:
            if as_dict:
                return list(csv.DictReader(f))
            return list(csv.reader(f))

    def total(self):
        with open(self.file, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            total = 0.0
            for row in reader:
                try:
                    total += float(row.get("Amount", 0) or 0)
                except ValueError:
                    continue
            return total

    def category_summary(self):
        summary = {}
        with open(self.file, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                cat = row.get("Category", "").strip()
                try:
                    amt = float(row.get("Amount", 0) or 0)
                except ValueError:
                    continue
                summary[cat] = summary.get(cat, 0) + amt
        return summary

    def delete_entry(self, index):
        with open(self.file, "r", encoding="utf-8") as f:
            rows = list(csv.reader(f))
        if index < 0 or index >= len(rows):
            return False
        rows.pop(index)
        with open(self.file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(rows)
        return True

if __name__ == "__main__":
    t = ExpenseTracker()
    t.add("Lunch", 150, "Food")
    t.add("Parking", 40, "Travel")
    print("All rows:", t.view())
    print("Total:", t.total())
    print("Summary:", t.category_summary())
