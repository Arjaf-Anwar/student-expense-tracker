"""File persistence layer for student expenses."""

from pathlib import Path
from models import Expense


class StorageError(Exception):
    """Raised when reading or writing expense records fails."""


class ExpenseStorage:
    """Handles loading, saving, and appending expense records."""

    def __init__(self, file_path="expenses_data.txt"):
        """Initialize storage with target file path."""
        self.file_path = Path(file_path)
        self.last_warnings = []

    def exists(self):
        """Return True if the backing data file exists."""
        return self.file_path.exists()

    def load(self):
        """Load valid Expense records from disk, skipping corrupt lines."""
        self.last_warnings = []
        items = []
        if not self.file_path.exists():
            return items
        try:
            with self.file_path.open("r", encoding="utf-8") as f:
                for line_num, line in enumerate(f, start=1):
                    if not line.strip():
                        continue
                    try:
                        items.append(Expense.from_line(line))
                    except ValueError as err:
                        self.last_warnings.append(f"Line {line_num}: {err}")
        except OSError as err:
            raise StorageError(f"Read failed: {err}") from err
        return items

    def save(self, items):
        """Overwrite the data file with all current Expense records."""
        try:
            with self.file_path.open("w", encoding="utf-8") as f:
                for item in items:
                    f.write(item.to_line() + "\n")
        except OSError as err:
            raise StorageError(f"Save failed: {err}") from err

    def append_expense(self, expense):
        """Append a single Expense record to the data file."""
        try:
            with self.file_path.open("a", encoding="utf-8") as f:
                f.write(expense.to_line() + "\n")
        except OSError as err:
            raise StorageError(f"Append failed: {err}") from err
