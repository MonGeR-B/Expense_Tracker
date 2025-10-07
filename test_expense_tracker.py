import tempfile
import os
from expense_tracker_v1 import add_expense, view_expenses, total_by_category, delete_entry
from expense_tracker_v2 import ExpenseTracker

def test_v1_tempfile():
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".csv")
    tmp_name = tmp.name
    tmp.close()
    try:
        add_expense("Coffee", 100, "Food", filename=tmp_name)
        add_expense("Snack", 50, "Food", filename=tmp_name)
        rows = view_expenses(filename=tmp_name)
        assert len(rows) == 3
        assert total_by_category("Food", filename=tmp_name) == 150.0
        assert delete_entry(1, filename=tmp_name) is True
        rows_after = view_expenses(filename=tmp_name)
        assert len(rows_after) == 2
        print("V1 tests passed.")
    finally:
        os.unlink(tmp_name)

def test_v2_tempfile():
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".csv")
    tmp_name = tmp.name
    tmp.close()
    try:
        tracker = ExpenseTracker(filename=tmp_name)
        tracker.add("Uber", 200, "Travel")
        tracker.add("Tea", 20, "Food")
        rows = tracker.view()
        assert len(rows) == 3
        assert abs(tracker.total() - 220.0) < 1e-6
        summary = tracker.category_summary()
        assert summary.get("Travel", 0) == 200.0
        assert tracker.delete_entry(1) is True
        rows_after = tracker.view()
        assert len(rows_after) == 2
        print("V2 tests passed.")
    finally:
        os.unlink(tmp_name)

if __name__ == "__main__":
    test_v1_tempfile()
    test_v2_tempfile()
