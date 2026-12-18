"""Bounded five-entry challenge to q+3, separate from four-entry replay."""
from itertools import combinations

from experiments.four import witness
from experiments.inverse_lists import abstract_lists, realize
from inverse import minimum_fleet
from preview import requirements


if __name__ == '__main__':
    tested = feasible = 0
    for events in sorted(abstract_lists(14, 5)):
        if len(events) != 5 or 2*events[0][0] >= events[0][1] or events[0][0] == 1:
            continue
        if any(h-t > g-k and t > g-k+1 for (k, g), (t, h) in combinations(events, 2)):
            continue
        if 2*events[1][0] >= events[1][1] and minimum_fleet(events[1:], 14) is None:
            continue
        tested += 1
        jobs = witness(events, 14, stop_at=8)
        if jobs:
            if max(jobs)[0] != 14 or requirements(jobs) != events:
                raise AssertionError((events, jobs))
            feasible += 1
            if len(jobs) > 8:
                print(events, jobs, realize(events, 14))
                break
    print(tested, feasible)
