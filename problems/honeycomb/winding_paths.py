"""Partition the winding probability by number of downward steps. See paths.md."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import comb

from cycle_weights import MAX_EXTRA, monotone_sums
from necklaces import data, display
from winding import B, GAIN, H, LIMIT, N, W, check_constants, monotone

BLOCK_LIMIT = 19


@cache
def regular_rows(h, t, displacement):
    """Signed odd runs in h rows using t extra pairs."""
    if (h + displacement) % 2:
        return 0

    def distribute(k, j):
        return comb(k+j-1, j) if k else int(j == 0)

    result = 0
    for j in range(t+1):
        positive = (h+2*t+displacement)//2 - 2*j
        if 0 <= positive <= h:
            result += (comb(h, positive) * distribute(positive, j)
                       * distribute(h-positive, t-j))
    return result


def block_chords(u, v, s, r):
    """Two rows surrounding the sole downward step. None means a collision."""
    def interval(a, b):
        return set(range(min(a, b), max(a, b)+1))

    def adjacent(a, b):
        return int(max(a)+1 == min(b) or max(b)+1 == min(a))

    a, b = interval(-u, 0), interval(v, v+r)
    c, d = interval(0, v), interval(-u-s, -u)
    if a & b or c & d:
        return None
    vertical = sum(i % 2 == 0 for i in (a | b) & (c | d)) - 3
    return adjacent(a, b) + adjacent(c, d) + vertical


def blocks(limit):
    """Group exceptional runs by extra pairs, absolute shift and chord count."""
    def options(budget, minimum):
        for i in range(budget+1):
            yield minimum+2*i, i
            yield -minimum-2*i, i

    groups = Counter()
    for u, i in options(limit-3, 2):
        if u < 0:
            continue  # include the reflected partner below
        for v, j in options(limit-3-i, 2):
            for s, k in options(limit-3-i-j, 1):
                for r, m in options(limit-3-i-j-k, 1):
                    c = block_chords(u, v, s, r)
                    if c is not None:
                        groups[3+i+j+k+m, abs(u+v+s+r), c] += 2
    return groups


def chord_cost(length, known, cap, mean):
    """Secant on [known, known+cap] with mean for the additional chords."""
    if min(cap, known, mean) < 0 or 2*(known+cap) > length:
        raise ValueError("invalid chord bound")
    base = W**(length-2*known)*B**(2*known)
    if not cap:
        return base
    return base * (1 + min(F(1), mean/cap)*((B/W)**(2*cap)-1))


def single_descent(h, t, groups):
    """Count and weight upper bound rooted at the prescribed downward edge."""
    length = 2*h+2*t
    total = F(0)
    count = 0
    for (extra, x, c), multiplicity in groups.items():
        if extra > t:
            continue
        d = t-extra
        ways = regular_rows(h-2, d, x)*multiplicity
        cap = min(t-c, 2*d)
        mean = F(d*(d+1), h-2)
        total += ways * chord_cost(length, c, cap, mean)
        count += ways
    return count, total * GAIN**max(0, 2*h-2*t+4)


def filtered_walks(h, limit):
    """Lifted counts by length, vertical winding and capped downward count."""
    # Six headings clockwise from up. Pack column coefficients as base-2^limit
    # digits. Each prefix has at most two continuations.
    unit = 1 << (limit*limit)
    dy = (1, 0, 0, -1, 0, 0)
    dx = (0, 1, 1, 0, -1, -1)
    states = {(1, 0, 0, 0, 0): unit}
    for length in range(2, limit+1):
        following = {}
        for (y, heading, previous, streak, down), value in states.items():
            for turn in (-1, 1):
                d = (heading+turn) % 6
                consecutive = streak+1 if turn == previous else 1
                height = y+dy[d]
                if consecutive >= 5 or height+(limit-length+1)//2 < h:
                    continue
                key = height, d, turn, consecutive, min(2, down+int(d == 3))
                if dx[d] > 0:
                    moved = value << limit
                elif dx[d] < 0:
                    moved = value >> limit
                else:
                    moved = value
                following[key] = following.get(key, 0) + moved
        states = following
        if length >= 2*h and length % 2 == 0:
            counts = Counter()
            for (y, d, _, _, down), value in states.items():
                if y > 0 and y % (2*h) == h and d in (1, 5):
                    counts[y//h, down] += (value >> (limit*limit)) % (1 << limit)
            yield length, counts


def probabilities():
    check_constants()
    if not MAX_EXTRA <= BLOCK_LIMIT < 2*H or LIMIT < 2*(H+BLOCK_LIMIT):
        raise ValueError("invalid length range")
    exact_counts = monotone_sums()
    groups = blocks(BLOCK_LIMIT)
    lower = overlap = upper = F(0)
    for length, walks in filtered_walks(H, LIMIT):
        t = length//2-H
        count = monotone(H, t)
        if walks[1, 0] != count:
            raise ArithmeticError("monotone walk count mismatch")
        remaining = sum(walks.values()) - count
        gain = GAIN**max(0, 2*H-2*t)
        if t <= MAX_EXTRA:
            n, lo, hi = exact_counts[t]
            if n != count:
                raise ArithmeticError("deletion count mismatch")
            lower += lo
            upper += hi
            overlap += n*B**length
        else:
            upper += count*gain*chord_cost(length, 0, t, F(t*(t-1), H-1))
        if t <= BLOCK_LIMIT:
            n, bound = single_descent(H, t, groups)
            if n*(H+1) > walks[1, 1]:
                raise ArithmeticError("too few one-descent walks")
            upper += H*bound
            remaining -= walks[1, 1]
        upper += remaining*gain*W**(2*H)*B**(2*t)
    upper += (2*B)**(LIMIT+1)/(2*(1-2*B))
    return N*lower - (N*overlap)**2/2, N*upper


def enclosure():
    low, high = probabilities()
    if not 0 < low < high < 1:
        raise ArithmeticError("invalid winding probabilities")
    a, b = data()[H]
    seam = F(4, N*2**N)
    lifted = F(2, 2*H*4**(2*H))
    return (a/H - high/((1-high)*2*H*N) - seam - lifted,
            b/H - low/(2*H*N) + seam)


if __name__ == "__main__":
    print("Height 28 path interval", display(enclosure()))
