def total_spending(items):
    return round(sum(x.amount for x in items), 2)

def average_spending(items):
    return round(total_spending(items) / len(items), 2) if items else 0.0

def totals_by_category(items):
    totals = {}
    for x in items:
        totals[x.category] = round(totals.get(x.category, 0.0) + x.amount, 2)
    return dict(sorted(totals.items(), key=lambda pair: pair[1], reverse=True))

def filter_category(items, category):
    target = category.strip().lower()
    return [x for x in items if x.category.lower() == target]

def search_items(items, keyword):
    word = keyword.strip().lower()
    return [x for x in items if word in x.title.lower() or word in x.notes.lower()]
