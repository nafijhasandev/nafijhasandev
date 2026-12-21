"""Fill sparse calendars with arcade enemies while keeping real stats intact."""

from copy import deepcopy
import json
import math
import random

from gh_space_shooter.constants import NUM_DAYS, NUM_WEEKS


def reinforced_calendar(contributions, minimum_fill=0.5):
    if not 0 <= minimum_fill <= 1:
        raise ValueError("Grid fill must be between zero and one")
    battle = deepcopy(contributions)
    weeks = battle["weeks"]
    while len(weeks) < NUM_WEEKS:
        weeks.append({"days": []})
    for week in weeks:
        while len(week["days"]) < NUM_DAYS:
            week["days"].append({"date": "", "count": 0, "level": 0})
    rng = random.Random(json.dumps(contributions, sort_keys=True))
    columns = [sum(day["level"] > 0 for day in week["days"]) for week in weeks]
    initial = sum(columns)
    target = math.ceil(NUM_WEEKS * NUM_DAYS * minimum_fill)
    for _ in range(max(0, target-initial)):
        # Balance the formation across the arena rather than making one dense corner.
        least_filled = min(columns)
        column = rng.choice([index for index, count in enumerate(columns) if count == least_filled])
        empty_days = [day for day in weeks[column]["days"] if day["level"] == 0]
        day = rng.choice(empty_days)
        day["level"] = rng.choice((1, 2, 2, 3, 3, 4))
        # These are arcade reinforcements, so their real contribution counts stay zero.
        columns[column] += 1
    return battle, max(0, target-initial)
