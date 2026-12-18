"""Bounds on sums of squared deletion ratios for monotone winding cycles."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache

from winding import H, N, monotone

DEPTH = 11
HISTORY = 3
MAX_EXTRA = 8
SCALE = 1 << 25
SIDE = 2*DEPTH + 1
CENTER = 1 << (DEPTH * (SIDE+1))


def ball(radius, up):
    """Reachable sites relative to a root whose vertical edge goes up or down."""
    sites = {(0, 0)}
    for _ in range(radius):
        horizontal = {(x+step, y) for x, y in sites for step in (-1, 1)}
        vertical = {(x, y + (1 if (x+y) % 2 != up else -1)) for x, y in sites}
        sites |= horizontal | vertical
    return sum(1 << ((y+DEPTH)*SIDE+x+DEPTH) for x, y in sites)


BALL = [[ball(d, up) for up in (0, 1)] for d in range(DEPTH+1)]


@lru_cache(maxsize=150000)
def message(depth, up, removed, unknown):
    """Bound the vacancy ratio times SCALE. Deleted or missing children give 0."""
    if removed & CENTER:
        return 0, 0
    if unknown & CENTER:
        return 0, SCALE
    if not depth:
        # At least the parent has been removed.
        return SCALE//3, SCALE
    removed |= CENTER
    clip = BALL[depth-1][1-up]
    low = high = SCALE
    for step in (-1, 1, SIDE if up else -SIDE):
        m = removed >> step if step > 0 else removed << -step
        if m & CENTER:
            continue
        u = unknown >> step if step > 0 else unknown << -step
        a, b = message(depth-1, 1-up, m & clip, u & clip)
        low += a
        high += b
    return SCALE*SCALE // high, (SCALE*SCALE + low-1) // low


def segment(y, left, right):
    """Bit mask for an inclusive horizontal interval relative to the root."""
    left, right = max(-DEPTH, left), min(DEPTH, right)
    if left > right or abs(y) > DEPTH:
        return 0
    return ((1 << (right-left+1))-1) << ((y+DEPTH)*SIDE+left+DEPTH)


@lru_cache(maxsize=50000)
def row_weight(history, run, wrap, origin):
    """Squared ratio for this row, scaled by 2^(48+2*abs(run))."""
    intervals = []
    end = 0
    for j, k in enumerate(history, 1):
        start = end-k
        intervals.append((-j, min(start, end), max(start, end)))
        end = start
    # For the four rows nearest the seam use the first two deleted sites.
    if wrap <= 4:
        intervals.append((wrap, origin, origin+1))

    low = high = 1
    for j in range(abs(run)+1):
        x = j if run > 0 else -j
        up = j % 2
        removed = 0
        for y, left, right in intervals:
            removed |= segment(y, left-x, right-x)
        if j:
            removed |= segment(0, -j, -1) if run > 0 else segment(0, 1, j)
        unknown = 0
        if len(history) == HISTORY:
            unknown |= segment(-HISTORY-1, -DEPTH, DEPTH)
        if wrap <= 4:
            unknown |= segment(wrap, origin+2-x, DEPTH)
            unknown |= segment(wrap+1, -DEPTH, DEPTH)
        else:
            unknown |= segment(wrap, -DEPTH, DEPTH)
        clip = BALL[DEPTH][up]
        a, b = message(DEPTH, up, removed & clip, unknown & clip)
        low *= a
        high *= b
    # Each of abs(run)+1 ratios was scaled by 2^25 before squaring.
    divisor = 1 << (48*abs(run)+2)
    return low*low // divisor, -((-high*high) // divisor)


def monotone_sums():
    """Return count and bounds per length, rooted at a prescribed upward edge."""
    if not (2*DEPTH < H and H+2*MAX_EXTRA+2*DEPTH < N and SCALE == 2**25):
        raise ValueError("invalid neighborhood or scale")
    # Key is horizontal displacement, used extra pairs and recent signed runs.
    states = {(0, 0, ()): (1, 1, 1)}
    for i in range(H):
        following = {}
        wrap = min(H-i, DEPTH+1)
        for (x, used, history), (lower, upper, count) in states.items():
            for extra in range(MAX_EXTRA-used+1):
                total = used + extra
                k = 1 + 2*extra
                for run in ((k,) if i == 0 else (k, -k)):
                    if abs(x+run) > H-i-1+2*(MAX_EXTRA-total) or (i == H-1 and x+run):
                        continue
                    l, u = row_weight(history, run, wrap, -x if wrap <= 4 else 0)
                    key = x+run, total, (run,) + history[:HISTORY-1]
                    a, b, n = following.get(key, (0, 0, 0))
                    following[key] = a + lower*l, b + upper*u, n + count
        states = following
    sums = defaultdict(lambda: (0, 0, 0))
    for (x, t, _), (l, u, n) in states.items():
        if x:
            raise ArithmeticError("open path")
        a, b, c = sums[t]
        sums[t] = a + l, b + u, c + n
    row_weight.cache_clear()
    message.cache_clear()
    result = {}
    for t in range(MAX_EXTRA+1):
        l, u, n = sums[t]
        if 2*n != monotone(H, t) or not 0 < l <= u:
            raise ArithmeticError("monotone sum failed")
        denominator = 1 << (48*H + 2*(H+2*t))
        result[t] = 2*n, Fraction(2*l, denominator), Fraction(2*u, denominator)
    return result
