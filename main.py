from datetime import date
from pathlib import Path
from analytics import average_spending, filter_category, search_items, total_spending, totals_by_category
from models import Expense
from storage import StorageError, load_expenses, save_expenses

DATA_FILE = Path("expenses_data.txt")

def ask_text(prompt, required=True):
    while True:
        val = input(prompt).strip()
        if val or not required:
            return val
        print("Cannot be empty.")

def ask_amount():
    while True:
        raw = input("Amount: ").strip().replace(",", ".")
        try:
            num = float(raw)
            if num > 0:
                return num
            print("Must be > 0.")
        except ValueError:
            print("Enter a valid number.")

def ask_date():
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

def add_item(items):
    title = ask_text("Title: ")
    category = ask_text("Category (Enter for General): ", required=False) or "General"
    amount = ask_amount()
    entry_date = ask_date()
    notes = ask_text("Notes (optional): ", required=False)
    items.append(Expense(title, amount, category, entry_date, notes))
    print("Added.")

def show_list(items, heading="All Expenses"):
    print(f"\n--- {heading} ---")
    if not items:
        print("No records.")
        return
    for i, item in enumerate(items, start=1):
        print(item.format_row(i))

def show_summary(items):
    print("\n--- Summary ---")
    if not items:
        print("No records.")
        return
    total = total_spending(items)
    print(f"Count: {len(items)} | Total: {total:.2f} | Avg: {average_spending(items):.2f}")
    for cat, amt in totals_by_category(items).items():
        pct = (amt / total) * 100 if total else 0
        print(f"  - {cat}: {amt:.2f} ({pct:.1f}%)")

def main():
    items = []
    try:
        items = load_expenses(DATA_FILE)
    except StorageError as err:
        print(err)

    while True:
        print("\n1.Add  2.List  3.Summary  4.Filter  5.Search  6.Delete  7.Save & Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_item(items)
        elif choice == "2":
            show_list(items)
        elif choice == "3":
            show_summary(items)
        elif choice == "4":
            cat = ask_text("Category: ")
            show_list(filter_category(items, cat), f"Category: {cat}")
        elif choice == "5":
            word = ask_text("Keyword: ")
            show_list(search_items(items, word), f"Search: {word}")
        elif choice == "6":
            show_list(items, "Delete")
            raw = input("Number to delete: ").strip()
            if raw.isdigit() and 1 <= int(raw) <= len(items):
                removed = items.pop(int(raw) - 1)
                print(f"Deleted: {removed.title}")
            else:
                print("Cancelled or invalid.")
        elif choice == "7":
            try:
                save_expenses(DATA_FILE, items)
                print("Saved to expenses_data.txt")
            except StorageError as err:
                print(err)
            break
        else:
            print("Enter 1-7.")

if __name__ == "__main__":
    main()
