"""Small exploratory examples for the December survey. No certificate inputs."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import fsum, log1p


def commands(end, demand, horizon):
    for slots in combinations(range(end), demand):
        yield tuple(int(t in slots) for t in range(horizon))


def pair(d, a, horizon, b):
    gap = horizon-d
    if gap < 2 or a == d or not 2 <= b <= horizon-2:
        return 0
    return max(0, d-max(1, a-b+2, b-a-gap+2))


def preview(jobs):
    """Small exact game. Known unit-rate on/off jobs, present from slot one."""
    horizon = max(end for end, _ in jobs)
    actions = {}
    for x in product(*(commands(d, a, horizon) for d, a in jobs)):
        path = tuple(zip(*x))
        total = tuple(map(sum, path))
        actions.setdefault(total, set()).add(path)

    def wins(paths, t, lead):
        if t == horizon:
            return True
        groups = {}
        for p in paths:
            groups.setdefault(p[:t+lead+1], []).append(p)
        for group in groups.values():
            # All paths in this information set need one common action.
            options = set.intersection(*({x[t] for x in paths[p]} for p in group))
            if not any(wins({p: {x for x in paths[p] if x[t] == z} for p in group},
                            t+1, lead) for z in options):
                return False
        return True

    return next(k for k in range(horizon) if wins(actions, 0, k))


def compare(limit, groups):
    count = 0
    for h in range(2, limit+1):
        for d in range(1, h):
            for left, right in groups:
                for x, y in product(combinations_with_replacement(range(1, d+1), left),
                                    combinations_with_replacement(range(1, h+1), right)):
                    jobs = [(d, a) for a in x] + [(h, b) for b in y]
                    conjecture = max(pair(d, a, h, b) for a in x for b in y)
                    actual = preview(jobs)
                    if actual != conjecture:
                        print("mismatch", jobs, conjecture, actual)
                    count += 1
    print("instances", limit, groups, count)


def ladder(n, b):
    """Graph distance in the ORIGINAL ladder. Vertices in column order."""
    sites = range(2*n)
    block = [sum(1 << j for j in sites
                 if abs(i//2-j//2) + (i%2 != j%2) <= b) for i in sites]
    full = (1 << (2*n))-1

    @cache
    def random_order(mask):
        if not mask:
            return Q(0), Q(0)
        first = second = Q(0)
        for i in sites:
            if mask >> i & 1:
                u, v = random_order(mask & ~block[i])
                first += 1+u
                second += 1+2*u+v
        return first/mask.bit_count(), second/mask.bit_count()

    def jammed(start, covered, size):
        if covered == full:
            yield size
            return
        for i in range(start, 2*n):
            if not covered >> i & 1:
                yield from jammed(i+1, covered | block[i], size+1)

    def moments(samples):
        counts = Counter(samples)
        return tuple(Q(sum(k**j*c for k, c in counts.items()), counts.total())
                     for j in (1, 2))

    dyn = random_order(full)
    static = moments(jammed(0, 0, 0))
    if n <= 4:
        def greedy(order):
            covered = count = 0
            for i in order:
                if not covered >> i & 1:
                    covered |= block[i]
                    count += 1
            return count
        assert dyn == moments(map(greedy, permutations(sites)))
        def maximal(mask):
            chosen = [i for i in sites if mask >> i & 1]
            return (all((block[i] & mask) == 1 << i for i in chosen) and
                    all(m & mask for m in block))
        assert static == moments(k.bit_count() for k in range(full+1) if maximal(k))
    return tuple((v-u*u)/n for u, v in (dyn, static))


def shear(depth, q):
    """Floating screen of E log(1+r_depth) and its second q derivative."""
    def words(a, b, switches, left):
        if not left:
            yield switches, log1p(a/b)
            return
        yield from words(a, a+b, switches, left-1)
        yield from words(b, a+b, switches+1, left-1)
    bins = [[] for _ in range(depth+1)]
    for k, val in words(1, 1, 0, depth):
        bins[k].append(val)
    terms = [fsum(vals)*q**k*(1-q)**(depth-k) for k, vals in enumerate(bins)]
    second = fsum(y*((k/q-(depth-k)/(1-q))**2-k/q**2-(depth-k)/(1-q)**2)
                  for k, y in enumerate(terms))
    return fsum(terms), second


if __name__ == "__main__":
    compare(8, [(1, 1)])
    compare(6, [(1, 2), (2, 1)])
    compare(5, [(1, 3), (2, 2), (3, 1)])
    for b in (2, 3):
        for n in (3, 4, 8, 12, 16):
            print("variance per rung", b, n, *(f"{float(x):.7f}" for x in ladder(n, b)))
    for depth in (8, 16):
        for q in (.25, .5, .75):
            print("shears", depth, q, *(f"{x:.7f}" for x in shear(depth, q)))
