"""Explore attainable retained requirement lists in small EV fleets.

This is an experimental search, separate from fixed verification. It
implements the pair formula directly and does not call production code.
"""
from itertools import combinations_with_replacement


def pair_events(jobs):
    events = []
    for i, (early_deadline, early_demand) in enumerate(jobs):
        for j in range(i + 1, len(jobs)):
            late_deadline, late_demand = jobs[j]
            if early_deadline > late_deadline:
                d, a = late_deadline, late_demand
                end, b = early_deadline, early_demand
            else:
                d, a = early_deadline, early_demand
                end, b = late_deadline, late_demand
            r = end - d
            if r < 2 or a == d or b < 2 or b >= end - 1:
                continue
            k = 1 + max(0, a - b + 1, b - a - r + 1)
            if k < d:
                events.append((k, d))
    return events


def retained(jobs):
    result = []
    last_deadline = 0
    for k, d in sorted(pair_events(jobs), key=lambda event: (event[0], -event[1])):
        if d > last_deadline:
            result.append((k, d))
            last_deadline = d
    return tuple(result)


def abstract_lists(horizon, max_length):
    possible = [
        (k, d)
        for d in range(2, horizon - 1)
        for k in range(1, d)
    ]
    result = {()}

    def extend(start, prefix):
        if prefix:
            result.add(tuple(prefix))
        if len(prefix) == max_length:
            return
        for index in range(start, len(possible)):
            pair = possible[index]
            if not prefix or (
                    pair[0] > prefix[-1][0] and
                    pair[1] > prefix[-1][1]):
                extend(index + 1, prefix + [pair])

    extend(0, [])
    return result


def extremal_fleet(count, horizon):
    maximum = min(count - 1, max(0, horizon - 3))
    if not maximum:
        return ((horizon, 1),) * count
    jobs = tuple((deadline, 1) for deadline in range(2, maximum + 2))
    terminal = (horizon, horizon - 2)
    return jobs + (terminal,) * (count - maximum)


def explore(horizon, count):
    types = [
        (deadline, demand)
        for deadline in range(1, horizon + 1)
        for demand in range(1, deadline + 1)
    ]
    observed = {}
    fleet_count = 0
    best = ()
    best_fleet = None
    for jobs in combinations_with_replacement(types, count):
        if jobs[-1][0] != horizon:
            continue
        fleet_count += 1
        sequence = retained(jobs)
        observed.setdefault(sequence, jobs)
        if len(sequence) > len(best):
            best, best_fleet = sequence, jobs

    bound = min(count - 1, max(0, horizon - 3))
    abstract = abstract_lists(horizon, bound)
    construction = extremal_fleet(count, horizon)
    assert len(best) == bound
    assert len(retained(construction)) == bound
    missing = sorted(abstract - set(observed))
    return fleet_count, bound, best_fleet, len(observed), len(abstract), missing


def main():
    for horizon in range(4, 9):
        for count in range(2, 5):
            fleet_count, bound, example, got, total, missing = explore(
                horizon, count
            )
            print(
                f"T={horizon} n={count}: fleets={fleet_count}, "
                f"max={bound}, lists={got}/{total}, "
                f"example={example}, missing={missing}"
            )


if __name__ == "__main__":
    main()
