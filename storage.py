from models import Expense

class StorageError(Exception):
    pass

def load_expenses(file_path):
    items = []
    if not file_path.exists():
        return items
    try:
        with file_path.open("r", encoding="utf-8") as f:
            for line_num, line in enumerate(f, start=1):
                if not line.strip():
                    continue
                try:
                    items.append(Expense.from_line(line))
                except ValueError as err:
                    print(f"Skipped line {line_num}: {err}")
    except OSError as err:
        raise StorageError(f"Read failed: {err}") from err
    return items

def save_expenses(file_path, items):
    try:
        with file_path.open("w", encoding="utf-8") as f:
            for item in items:
                f.write(item.to_line() + "\n")
    except OSError as err:
        raise StorageError(f"Save failed: {err}") from err
