"""Calendar labels reflect real dates without affecting target positions."""

from datetime import date

MONTH_NAMES = ("Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def month_labels(data):
    labels = []
    last_month = None
    for column, week in enumerate(data["weeks"]):
        if not week["days"]:
            continue
        first = date.fromisoformat(week["days"][0]["date"])
        month = (first.year, first.month)
        if month != last_month:
            if not labels or column - labels[-1][0] >= 3:
                labels.append((column, MONTH_NAMES[first.month-1]))
            last_month = month
    return tuple(labels)
