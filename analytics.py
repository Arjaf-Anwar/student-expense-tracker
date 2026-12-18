"""Analytics and filtering utilities for expense records."""


class ExpenseAnalytics:
    """Computes totals, averages, breakdowns, and queries over expenses."""

    def __init__(self, records):
        """Store a copy of expense records for analysis."""
        self.records = list(records)

    def total_spending(self):
        """Return total spending rounded to two decimals."""
        return round(sum(x.amount for x in self.records), 2)

    def average_spending(self):
        """Return average expense amount, or 0.0 if empty."""
        return round(self.total_spending() / len(self.records), 2) if self.records else 0.0

    def totals_by_category(self):
        """Return a dict of category totals sorted descending."""
        totals = {}
        for x in self.records:
            totals[x.category] = round(totals.get(x.category, 0.0) + x.amount, 2)
        return dict(sorted(totals.items(), key=lambda pair: pair[1], reverse=True))

    def filter_category(self, category):
        """Return expenses matching the given category (case-insensitive)."""
        target = category.strip().lower()
        return [x for x in self.records if x.category.lower() == target]

    def search_items(self, keyword):
        """Return expenses whose title or notes contain the keyword."""
        word = keyword.strip().lower()
        return [x for x in self.records if word in x.title.lower() or word in x.notes.lower()]
