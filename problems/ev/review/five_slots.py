"""Replay the five-hour review example, using only the standard library.

The game tree starts from all labelled schedules. No pair formula or
dispatcher is used to decide which calendars win.
"""
from collections import defaultdict
from itertools import combinations_with_replacement, product


JOBS = ((3, 2), (5, 2), (5, 1))  # Inclusive deadline and exact demand
HOURS = 5


def schedules_by_profile():
    """Group all individual schedules by their vector of hourly totals."""
    rows = []
    for deadline, demand in JOBS:
        rows.append([row + (0,) * (HOURS - deadline)
                     for row in product((0, 1), repeat=deadline)
                     if sum(row) == demand])
    groups = defaultdict(list)
    for schedule in product(*rows):
        columns = tuple(zip(*schedule))
        groups[tuple(map(sum, columns))].append(columns)
    return dict(groups)


def can_dispatch(menus, calendar, hour=0):
    """Each observation requires a common action with a winning future."""
    if hour == HOURS:
        return all(menus.values())

    # Past decisions already restrict each menu. Since prefix lengths are
    # nondecreasing, an observed prefix also determines all earlier observations.
    observations = defaultdict(dict)
    for profile, plans in menus.items():
        observations[profile[:calendar[hour]]][profile] = plans

    for group in observations.values():
        actions = set.intersection(*(
            {plan[hour] for plan in plans} for plans in group.values()
        ))
        for action in actions:
            kept = {profile: [plan for plan in plans if plan[hour] == action]
                    for profile, plans in group.items()}
            if can_dispatch(kept, calendar, hour + 1):
                break
        else:
            return False
    return True


def check():
    menus = schedules_by_profile()
    if (sum(map(len, menus.values())), len(menus)) != (150, 63):
        raise AssertionError("Expected 150 schedules and 63 power profiles")

    for profile, expected in [((1, 1, 3, 0, 0), 1), ((1, 1, 0, 2, 1), 2)]:
        energy = {plan[0][0] + plan[1][0] for plan in menus[profile]}
        if energy != {expected}:
            raise AssertionError((profile, energy))
        print(profile, "forces A to receive", expected, "kWh by hour 2")

    calendars = [c for c in combinations_with_replacement(range(1, HOURS + 1), HOURS)
                 if all(t <= end for t, end in enumerate(c, 1))]
    winners = [c for c in calendars if can_dispatch(menus, c)]
    if (len(calendars), len(winners)) != (42, 32):
        raise AssertionError("Unexpected calendar counts")
    if winners != [c for c in calendars if c[1] >= 3]:
        raise AssertionError("The winning calendars differ from the proposed criterion")
    least = tuple(map(min, zip(*winners)))
    if least != (1, 3, 3, 4, 5) or least not in winners:
        raise AssertionError(least)
    print("150 schedules, 63 profiles, 32 of 42 calendars sufficient")
    print("Least sufficient calendar", least)


if __name__ == "__main__":
    check()
