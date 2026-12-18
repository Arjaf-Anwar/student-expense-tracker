"""Command-line application entry point for Student Expense Tracker."""

from datetime import date
from analytics import ExpenseAnalytics
from models import Expense
from storage import ExpenseStorage, StorageError


class ExpenseTrackerApp:
    """Interactive CLI controller for managing student expenses."""

    def __init__(self, data_file="expenses_data.txt"):
        """Initialize storage and in-memory expense list."""
        self.storage = ExpenseStorage(data_file)
        self.records = []

    def ask_amount(self):
        """Prompt until a valid positive numeric amount is entered."""
        while True:
            raw = input("Amount: ").strip().replace(",", ".")
            try:
                num = float(raw)
                if num > 0:
                    return num
                print("Must be > 0.")
            except ValueError:
                print("Enter a valid number.")

    def ask_date(self):
        """Prompt for an ISO date, defaulting to today."""
        today = date.today().isoformat()
        while True:
            raw = input(f"Date YYYY-MM-DD (Enter for {today}): ").strip()
            if not raw:
                return today
            try:
                date.fromisoformat(raw)
                return raw
            except ValueError:
                print("Use YYYY-MM-DD.")

    def add_expense(self):
        """Collect inputs from the user and append a validated Expense."""
        title = input("Title: ").strip() or "Untitled"
        category = input("Category (Enter for General): ").strip() or "General"
        amount = self.ask_amount()
        entry_date = self.ask_date()
        notes = input("Notes (optional): ").strip()
        try:
            self.records.append(Expense(title, amount, category, entry_date, notes))
            print("Added.")
        except ValueError as err:
            print(f"Error: {err}")

    def show_list(self, items=None, heading="All Expenses"):
        """Print a numbered list of expense records."""
        rows = self.records if items is None else items
        print(f"\n--- {heading} ---")
        if not rows:
            print("No records.")
            return
        for i, item in enumerate(rows, start=1):
            print(item.format_row(i))

    def show_summary(self):
        """Print count, total, average, and category percentage breakdown."""
        stats = ExpenseAnalytics(self.records)
        total = stats.total_spending()
        print(f"\nCount: {len(self.records)} | Total: {total:.2f} | Avg: {stats.average_spending():.2f}")
        for cat, amt in stats.totals_by_category().items():
            pct = (amt / total) * 100 if total else 0
            print(f"  - {cat}: {amt:.2f} ({pct:.1f}%)")

    def run(self):
        """Run the main interactive CLI loop."""
        try:
            self.records = self.storage.load()
        except StorageError as err:
            print(err)
        while True:
            print("\n1.Add  2.List  3.Summary  4.Filter  5.Search  6.Delete  7.Save & Exit")
            choice = input("Choose: ").strip()
            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.show_list()
            elif choice == "3":
                self.show_summary()
            elif choice == "4":
                cat = input("Category: ").strip()
                self.show_list(ExpenseAnalytics(self.records).filter_category(cat), f"Category: {cat}")
            elif choice == "5":
                word = input("Keyword: ").strip()
                self.show_list(ExpenseAnalytics(self.records).search_items(word), f"Search: {word}")
            elif choice == "6":
                self.show_list(heading="Delete")
                raw = input("Number to delete: ").strip()
                if raw.isdigit() and 1 <= int(raw) <= len(self.records):
                    removed = self.records.pop(int(raw) - 1)
                    print(f"Deleted: {removed.title}")
                else:
                    print("Cancelled or invalid.")
            elif choice == "7":
                try:
                    self.storage.save(self.records)
                    print("Saved to expenses_data.txt")
                except StorageError as err:
                    print(err)
                break
            else:
                print("Enter 1-7.")


if __name__ == "__main__":
    ExpenseTrackerApp().run()
