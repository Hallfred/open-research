"""Exact marked odd cycles in a slab with periodic height and free side buffers."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from argparse import ArgumentParser


def half(h, start, last, step):
    """Single-layer counts for successive free-ended strips."""
    vector = [1] + [0]*((1 << h)-1)
    entries = [vector[:]]
    for x in range(start, last, step):
        for y in range(x % 2, h, 2):
            a, b = 1 << y, 1 << ((y+1) % h)
            for i in range(1 << h):
                if i & (a | b):
                    continue
                j, k, l = i | a, i | b, i | a | b
                w, u, v, z = vector[i], vector[j], vector[k], vector[l]
                vector[i], vector[j] = 2*w + u + v + z, w + v
                vector[k], vector[l] = w + u, w
        entries.append(vector[:])
    return entries


# At each row a symbol 0..3 denotes a pair of residual matching bits.
# A strand paired to row j has symbol +/- (4+j), signed by target label.
def colour(x):
    return 1 if x >= 4 else 2 if x <= -4 else 0


@lru_cache(None)
def residual(a, b):
    """Actions on two ordinary rows. A free vertical edge can be chosen
    independently in each matching that has no occupied endpoint."""
    return [(i, j, 1 << (3 ^ (a | b | i | j)).bit_count())
            for i in range(4) if not (a & i)
            for j in range(4) if not (b & j)]


def local(dp, row, h, allowed):
    """Process one vertical pair. Both target labels share the same frontier."""
    result = defaultdict(int)
    i, j = row, (row+1) % h
    for (s, parity, done), weight in dp.items():
        a, b = s[i], s[j]
        p, q = colour(a), colour(b)
        t = list(s)
        if not p and not q:
            for u, v, k in residual(a, b):
                t[i], t[j] = u, v
                result[tuple(t), parity, done] += weight*k
            # Start a new path of either target using a vertical edge.
            if not (a or b):
                for c, sign in ((1, 1), (2, -1)):
                    if allowed & c and not (done & c):
                        t[i], t[j] = sign*(4+j), sign*(4+i)
                        result[tuple(t), parity ^ (c if j == 0 else 0), done] += weight
        elif bool(p) != bool(q):
            # Either go straight, or turn and switch rows through this edge.
            c = p or q
            source, other = (i, j) if p else (j, i)
            for u in range(4):
                if not (s[other] & u):
                    t[other] = u
                    result[tuple(t), parity, done] += weight
            if not s[other]:
                mate = abs(s[source])-4
                t[mate] = (1 if c == 1 else -1)*(4+other)
                t[source], t[other] = 0, s[source]
                result[tuple(t), parity ^ (c if j == 0 else 0), done] += weight
        else:
            # Both strands can go straight. Equal labels may instead join.
            result[s, parity, done] += weight
            if p != q:
                continue
            r, k = abs(a)-4, abs(b)-4
            parity ^= p if j == 0 else 0
            t[i] = t[j] = 0
            if r != j:
                # Join two paths.
                t[r], t[k] = b, a
                result[tuple(t), parity, done] += weight
            elif parity & p and all(colour(x) != p for x in t):
                # Only one cycle per label. Its two alternating colourings
                # give the factor 2. A partial path cannot survive closure.
                result[tuple(t), parity, done | p] += 2*weight
    return result


def slab(h, width, buffer, gap=None, verbose=False):
    """Probability of one or two proper marks supported in [0,width)."""
    if h < 4 or h % 2 or width < 2 or buffer < 0:
        raise ValueError('invalid dimensions')
    if gap is not None and not 0 < gap < width:
        raise ValueError('invalid gap')
    left = half(h, -buffer, 0, 1)[-1]
    right = half(h, width + buffer - 1, -buffer-1, -1)
    z = right[-1][0]
    target = 1 if gap is None else 3
    dp = {}
    for a, u in enumerate(left):
        for b, v in enumerate(left):
            if u and v:
                s = tuple(((a >> i) & 1) + 2*((b >> i) & 1) for i in range(h))
                dp[s, 0, 0] = u*v
    numerator = 0
    for x in range(width):
        allowed = 1 if gap is None or x < gap else 3
        for y in range(x % 2, h, 2):
            dp = local(dp, y, h, allowed)
        current = {}
        tail = right[width + buffer - x - 1]
        for key, weight in dp.items():
            s, parity, done = key
            if x == 0 and not any(a >= 4 for a in s):
                continue
            if x == gap and not any(a <= -4 for a in s):
                continue
            if done == target:
                a = sum((v & 1) << i for i, v in enumerate(s))
                b = sum(((v >> 1) & 1) << i for i, v in enumerate(s))
                numerator += weight * tail[a] * tail[b]
            else:
                current[key] = weight
        dp = current
        if verbose:
            print('x', x, len(dp), float(Q(numerator,z*z)), flush=True)
    return Q(numerator,z*z)


def bounds(h, width, buffer, gap, one, two):
    """Translate exact slab probabilities to intervals for all even N >= 100h."""
    if width + 2*buffer >= 100*h or not 0 < gap < width:
        raise ValueError("invalid geometry")
    q = Q(8*h*width, 2**buffer)
    if q >= 1:
        raise ValueError("buffer too short")
    lo, hi = 1-q, 1/(1-q)

    def tail(i):
        return Q(8*h, 2**(h+2*(width-i)))

    full = Q(8*h*100*h, 2**(100*h))
    p, P = lo*one, hi*one + tail(0)
    a, A = lo*two, hi*two + P*(tail(0)+tail(gap))
    return (p, P+full), (a, A+full), (a/(P+full)**2, (A+full)/p**2)


def estimate(h, width=24, buffer=60, gap=2, verbose=False, exact=False):
    """Compute the one- and two-point slab probabilities, then bound errors."""
    if gap is None or not 0 < gap < width or width + 2*buffer >= 100*h:
        raise ValueError('invalid geometry')
    one = slab(h, width, buffer, verbose=verbose)
    if exact:
        print('one', one, flush=True)
    two = slab(h, width, buffer, gap, verbose=verbose)
    if exact:
        print('two', two, flush=True)
    return bounds(h, width, buffer, gap, one, two)


def decimal_bounds(pair, places=27):
    """Outward rounded fixed-point interval for nonnegative rationals."""
    n = 10**places
    def show(k):
        return f"{k//n}.{k%n:0{places}d}"
    lo, hi = pair
    return show((n*lo)//1), show(-((-n*hi)//1))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--height', type=int, choices=(4,6,8),
                        help='Default is 4 and 6. Height 8 takes several minutes.')
    parser.add_argument('--gap', type=int, default=2)
    parser.add_argument('--exact', action='store_true', help='Print raw slab fractions')
    parser.add_argument('--verbose', action='store_true', help='Show states per column')
    args = parser.parse_args()
    for h in ((args.height,) if args.height else (4,6)):
        width, buffer = (20,50) if h == 8 else (24,60)
        print('height', h, 'width', width, 'buffer', buffer, 'gap', args.gap, flush=True)
        result = estimate(h, width, buffer, args.gap, args.verbose, args.exact)
        for label, interval in zip(('one', 'two', 'ratio'), result):
            print(label, *decimal_bounds(interval), flush=True)
