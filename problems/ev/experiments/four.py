"""Search for an eight-job minimum. Demand coordinates. Outside replay.

From problems/ev run python3 -B -m experiments.four. See boundary.md.
"""
from functools import lru_cache
from itertools import combinations

from experiments.inverse_lists import realize
from preview import requirements


@lru_cache(None)
def partners(k, d, horizon):
    # For index k > 1, one of the two nonconstant terms equals k.
    return [((d, a), (h, b)) for a in range(1, d)
            for h in range(d+2, horizon+1)
            for b in (a+2-k, a+h-d+k-2) if 2 <= b <= h-2]


def witness(events, horizon, *, stop_at=7):
    """Return a realization, preferring sizes <= stop_at, or None.

    Also used by the five-entry challenge. Requires k1 >= 2.
    """
    k, d = events[0]
    last = events[-1][1]
    assert k >= 2 and len(events) >= 2
    full = (1 << (d-1))-1

    def mask(job):
        h, b = job
        if h < d+2 or b == 1 or b == h-1:
            return full
        lo = max(1, d+3-k-h+b)
        hi = min(d-1, b+k-3)
        return full ^ ((1 << hi)-(1 << (lo-1)))

    def compatible(x, y):
        (h, a), (end, b) = (x, y) if x[0] <= y[0] else (y, x)
        if end < h+2 or b == 1 or b == end-1:
            return True
        bound = next((t for t, g in events if h <= g), horizon+1)
        return max(2+a-b, 2+h-a-end+b) >= bound

    def extend(i, jobs, safe):
        if i == 0:
            # Pick a safe bit next to an unsafe one.
            excluded = full ^ safe
            adjacent = safe & ((excluded << 1) | (excluded >> 1))
            assert adjacent
            result = ((d, adjacent.bit_length()),) + tuple(sorted(jobs))
            if result[-1][0] < horizon:
                result += ((horizon, horizon),)
            return result
        found = None
        for x, y in partners(*events[i], horizon):
            if i == len(events)-1 and 2*x[1] > last:
                continue  # Global complementation.
            remaining = safe & mask(x) & mask(y)
            if remaining and all(compatible(j, x) and compatible(j, y) for j in jobs):
                answer = extend(i-1, jobs | {x, y}, remaining)
                if answer:
                    if len(answer) <= stop_at:
                        return answer
                    found = answer
        return found

    return extend(len(events)-1, set(), full)


def candidates(last):
    for d, e, f in combinations(range(4, last), 3):
        if e < d+2:
            continue
        for a, b, c, m in combinations(range(2, last), 4):
            if b >= e or c >= f or 2*a > d:
                continue
            events = ((a, d), (b, e), (c, f), (m, last))
            if any(h-t > g-k and t > g-k+1
                   for (k, g), (t, h) in combinations(events, 2)):
                continue
            if 2*b > e and (f-c > e-b or last-m > f-c):
                continue
            yield events


def scan(first=8, stop=20):
    tested = feasible = checked = 0
    for last in range(first, stop):
        horizon = last+3
        for events in candidates(last):
            jobs = witness(events, horizon)
            tested += 1
            if jobs:
                if requirements(jobs) != events or jobs[-1][0] != horizon:
                    raise AssertionError((events, jobs))
                feasible += 1
                if len(jobs) > 7:
                    print("Candidate", events, jobs, flush=True)
            if last <= 10:
                other = realize(events, horizon, max_jobs=7)
                if bool(jobs and len(jobs) <= 7) != bool(other):
                    raise AssertionError((events, other, jobs))
                checked += 1
        print(last, tested, feasible, checked, flush=True)


if __name__ == "__main__":
    scan()
