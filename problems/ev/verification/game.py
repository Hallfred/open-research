"""Finite backward induction. No preview formula or greedy exchanges used."""
from collections import defaultdict
from functools import cache
from itertools import combinations_with_replacement, product


def fleets(n, horizon):
    types = [(d, a) for d in range(1, horizon+1) for a in range(1, d+1)]
    return combinations_with_replacement(types, n)


def histogram(jobs):
    counts = defaultdict(int)
    for row in jobs:
        counts[row] += 1
    return tuple(sorted(counts.items()))


@cache
def moves(state):
    """All (command, next histogram) pairs, retaining only completable rows."""
    choices = [range(n if a == d else 0, n+1) for (d, a), n in state]
    out = defaultdict(set)
    for take in product(*choices):
        after = defaultdict(int)
        for ((d, a), n), k in zip(state, take):
            if k and a > 1:
                after[d-1, a-1] += k
            if k < n:
                after[d-1, a] += n-k
        out[sum(take)].add(tuple(sorted(after.items())))
    return {p: frozenset(states) for p, states in out.items()}


@cache
def reveal(frontier):
    """The adversary may use any offline realization of its entire prefix."""
    by_command = defaultdict(set)
    for state in frontier:
        for p, targets in moves(state).items():
            by_command[p].update(targets)
    return tuple((p, frozenset(targets)) for p, targets in by_command.items())


@cache
def win(actual, visible, frontier, lead):
    # Empty histograms can emit zeros forever, so pad the horizon by zeros.
    if not actual:
        return not any(visible) and frontier == frozenset({()})
    if len(visible) <= lead:
        return all(win(actual, visible+(p,), updated, lead)
                   for p, updated in reveal(frontier))
    return any(win(after, visible[1:], frontier, lead)
               for after in moves(actual).get(visible[0], ()))


def possible(jobs, lead):
    start = histogram(jobs)
    return win(start, (), frozenset({start}), lead)
