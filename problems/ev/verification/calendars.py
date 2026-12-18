"""Explicit labeled plans, solved backward without histograms or pair rules."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product


def calendars(horizon):
    """All nondecreasing prefix lengths F(t) with t <= F(t) <= horizon."""
    for f in combinations_with_replacement(range(1, horizon+1), horizon):
        if all(t <= end for t, end in enumerate(f, 1)):
            yield f


def plans(jobs):
    """Map each feasible total profile to its complete labeled schedules."""
    horizon = max(d for d, _ in jobs)
    actions = defaultdict(set)
    for schedule in product(*(combinations(range(d), a) for d, a in jobs)):
        columns = [0]*horizon
        for i, slots in enumerate(schedule):
            for t in slots:
                columns[t] |= 1 << i
        actions[tuple(x.bit_count() for x in columns)].add(tuple(columns))
    return actions


def attainable(actions, f):
    """Can each observation admit a common action history with a winning future?"""
    choices = actions
    for t in range(len(f)-1, 0, -1):
        parents = {}
        for observed, histories in choices.items():
            parent = observed[:f[t-1]]
            truncated = {history[:t] for history in histories}
            if parent in parents:
                parents[parent].intersection_update(truncated)
                if not parents[parent]:
                    return False
            else:
                parents[parent] = truncated
        choices = parents
    return True
