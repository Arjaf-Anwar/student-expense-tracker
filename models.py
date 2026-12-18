from dataclasses import dataclass
from datetime import date

@dataclass
class Expense:
    title: str
    amount: float
    category: str
    entry_date: str
    notes: str = ""

    def __post_init__(self):
        self.title = self.title.strip()
        self.category = self.category.strip().title() if self.category.strip() else "General"
        self.notes = self.notes.strip()
        if not self.title:
            raise ValueError("Title cannot be empty.")
        self.amount = round(float(self.amount), 2)
        if self.amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        date.fromisoformat(self.entry_date)

    def to_line(self):
        clean_notes = self.notes.replace("|", "/")
        return f"{self.entry_date}|{self.category}|{self.amount:.2f}|{self.title}|{clean_notes}"

    @classmethod
    def from_line(cls, raw_line):
        parts = raw_line.strip().split("|")
        if len(parts) not in (4, 5):
            raise ValueError("Bad record format.")
        return cls(
            entry_date=parts[0].strip(),
            category=parts[1].strip(),
            amount=float(parts[2].strip()),
            title=parts[3].strip(),
            notes=parts[4].strip() if len(parts) == 5 else "",
        )

    def format_row(self, idx):
        note_part = f" - {self.notes}" if self.notes else ""
        return f"{idx}. [{self.entry_date}] {self.category} | {self.amount:.2f} | {self.title}{note_part}"
