"""Reconstruct the height-28 path calculation. Import the producer only to compare."""
from collections import Counter, defaultdict
import ctypes
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import prod
from pathlib import Path
import sys


def reverse_words(library):
    """Build suffixes. Settle a row when all three preceding runs are known."""
    grid = ctypes.CDLL(library).grid_row
    grid.argtypes = [ctypes.c_int]*6 + [ctypes.POINTER(ctypes.c_uint32)]
    grid.restype = ctypes.c_int
    output = (ctypes.c_uint32*36)()

    @cache
    def factor(history, run, seam, start):
        if not grid(*((0,)*(3-len(history)) + history), run, seam, start, output):
            raise ValueError("grid bounds exceeded")
        end = 2*(abs(run)+1)
        divisor = 2**(48*abs(run)+2)
        return (prod(output[:end:2])**2//divisor,
                -(-prod(output[1:end:2])**2//divisor))

    # Distance to the first row after wrapping. A path of 11 steps
    # contains at most six vertical steps.
    states = {(0, 0, ()): (1, 1, 1)}
    for i in reversed(range(28)):
        following = {}
        seam = min(7, 28-i-3)
        for (x, used, pending), (ways, low, high) in states.items():
            for run in range(2*used-17, 18-2*used, 2):
                t = used + abs(run)//2
                if (i == 0 and (run > 0 or x+run)) or abs(x+run) > i+2*(8-t):
                    continue
                word = (run,) + pending
                l, u = low, high
                if len(word) == 4:
                    origin = x-pending[0]-pending[1] if seam <= 4 else 0
                    a, b = factor(word[:3], word[3], seam, origin)
                    l *= a
                    u *= b
                key = x+run, t, word[:3]
                n, p, q = following.get(key, (0, 0, 0))
                following[key] = n+ways, p+l, q+u
        states = following

    result = defaultdict(lambda: (0, 0, 0))
    for (x, t, word), (ways, low, high) in states.items():
        if x:
            raise ArithmeticError("suffix did not close")
        for j in range(3):
            a, b = factor(word[:j], word[j], 7, 0)
            low *= a
            high *= b
        n, p, q = result[t]
        result[t] = n+2*ways, p+2*low, q+2*high
    factor.cache_clear()
    return {t: (n, Q(p, 2**(1400+4*t)), Q(q, 2**(1400+4*t)))
            for t, (n, p, q) in result.items()}


def walk_table():
    """Recognize forbidden words in absolute directions. Pack heights by column."""
    forbidden = {"UD", "DU", "LR", "RL"}
    for word in ("URRDLL", "ULLDRR"):
        forbidden.update(word[j:]+word[:j] for j in range(6))
    prefixes = {s[:j] for s in forbidden for j in range(1, len(s))}

    @cache
    def edges(tail, parity):
        result = []
        for step in ("D" if parity else "U", "L", "R"):
            extended = tail+step
            if any(extended.endswith(bad) for bad in forbidden):
                continue
            state = max((p for p in prefixes if extended.endswith(p)), key=len)
            result.append((state, (step == "R")-(step == "L"),
                           (step == "U")-(step == "D")))
        return result

    # Start after U. To avoid shifting by negative amounts at the bottom,
    # give height -96 the least significant digit.
    active = {(0, "U", 0): 1 << (192*97)}
    for length in range(2, 193):
        following = {}
        for (x, tail, down), packed in active.items():
            for state, dx, dy in edges(tail, (length-1) % 2):
                column = x+dx
                if abs(column) > 192-length:
                    continue
                key = column, state, min(2, down+(dy < 0))
                value = packed << 192 if dy > 0 else packed >> 192 if dy < 0 else packed
                following[key] = following.get(key, 0) + value
        active = following
        if length >= 56 and not length % 2:
            values = Counter()
            for (x, tail, down), packed in active.items():
                if not x and tail[-1] in "LR":
                    for winding in (1, 3):
                        values[winding, down] += (packed >> (192*(96+28*winding))) % 2**192
            yield length, values


@cache
def runs(rows, pairs, shift):
    """Prepend a signed odd run. No assumption on numbers of each sign."""
    if not rows:
        return int(pairs == shift == 0)
    if abs(shift) > rows+2*pairs:
        return 0
    return sum(runs(rows-1, pairs-k, shift+sign*(2*k+1))
               for k in range(pairs+1) for sign in (-1, 1))


def exceptional():
    """Trace every two-row block. Count unused internal edges in the induced graph."""
    groups = Counter()
    # All choices of four nonnegative extra-pair counts summing to <=16.
    for i, j, k, m in combinations(range(20), 4):
        magnitudes = 2*i+1, 2*(j-i), 2*(k-j), 2*(m-k)-1
        for signs in product((-1, 1), repeat=4):
            lengths = tuple(a*b for a, b in zip(magnitudes, signs))
            x = -sum(lengths[:2])
            sites = set()
            for y, length in zip((-1, 0, -1, 0), lengths):
                sites.add((x, y))
                for _ in range(abs(length)):
                    x += 1 if length > 0 else -1
                    sites.add((x, y))
            # m=3 at minimum. There are 2m horizontal edges and 3 vertical.
            if len(sites) != 2*m+4:
                continue
            edges = sum((u+1, v) in sites for u, v in sites)
            edges += sum(v == -1 and u % 2 == 0 and (u, 0) in sites for u, v in sites)
            groups[m, sum(lengths), edges-(2*m+3)] += 1
    return groups


W, B, J = Q("0.2641"), Q("0.3172"), Q("0.9912")


@cache
def secant(t, chords, room, mean):
    """Price the endpoints separately and interpolate by the mean bound."""
    def price(n):
        return B**(2*n)*W**(56+2*(t-n))

    if not (0 <= chords <= chords+room <= t and mean >= 0):
        raise ArithmeticError("chord range")
    if not room or mean >= room:
        return price(chords+room)
    return ((room-mean)*price(chords)+mean*price(chords+room))/room


def descents():
    counts = Counter()
    weights = Counter()
    for (used, shift, chords), number in exceptional().items():
        for free in range(20-used):
            ways = number*runs(26, free, -shift)
            if not ways:
                continue
            t = used+free
            counts[t] += ways
            estimate = secant(t, chords, min(2*free, t-chords), Q(free*(free+1), 26))
            weights[t] += ways*estimate
    return [(counts[t], weights[t]*J**(60-2*t)) for t in range(20)]


def probability(words, walks, one):
    # Work in the whole 28 by 1024 torus, converting each class separately.
    first = 1024*sum(low for _, low, _ in words.values())
    union = 1024*sum(n*B**(56+2*t) for t, (n, _, _) in words.items())
    upper = 1024*sum(high for _, _, high in words.values())
    upper += 28*1024*sum(high for _, high in one)
    for t in range(69):
        counts = walks[56+2*t]
        n = runs(28, t, 0)
        if n != counts[1, 0]:
            raise ArithmeticError("wrong monotone count")
        j = J**(2*max(28-t, 0))
        if t > 8:
            upper += 1024*j*n*secant(t, 0, t, Q(t*(t-1), 27))
        rest = sum(v for (w, d), v in counts.items() if w != 1 or d >= 2 or (d and t > 19))
        upper += 1024*j*rest*secant(t, t, 0, 0)
    upper += 1024*B*(2*B)**192/(1-2*B)
    return first-union**2/2, upper


def pressure():
    """Read the height-28 line directly and invert exp on a rational grid."""
    path = Path(__file__).resolve().parents[1] / "necklace-ratios.txt"
    h, size, i, m, j, n, a, b, c, d = map(int, path.read_text().splitlines()[-1].split())
    if (h, size, i, j) != (28, 1182, 8, 8) or min(a, b, c, d, m, n) <= 0:
        raise ValueError("unexpected certificate")
    low = Q(65536*a, b)
    high = Q(65536*c*(m+1)*(n+1), d*m*n)
    grid = 10**34

    def below(u, ratio):
        # Enclose exp(u/grid) by the degree-120 Taylor polynomial and
        # twice its first omitted term. Accumulate with a common denominator.
        term = total = denominator = 1
        for k in range(1, 121):
            denominator *= k*grid
            term *= u
            total = total*k*grid+term
        if total*ratio.denominator > ratio.numerator*denominator:
            return False
        if (total*121*grid+2*term*u)*ratio.denominator < ratio.numerator*denominator*121*grid:
            return True
        raise ArithmeticError("exponential brackets inconclusive")

    def floor_log(ratio):
        l, r = 16*grid, 17*grid
        if not below(l, ratio) or below(r, ratio):
            raise ValueError("log outside initial range")
        while r-l > 1:
            mid = (l+r)//2
            if below(mid, ratio):
                l = mid
            else:
                r = mid
        return l

    return Q(floor_log(low), grid), Q(floor_log(high)+1, grid)


def audit(library):
    words = reverse_words(library)
    walks = dict(walk_table())
    one = descents()
    low, high = probability(words, walks, one)
    if not 0 < low <= high < 1:
        raise ArithmeticError("winding probability range")
    left, right = pressure()
    # Work in log counts for the entire torus until the final division.
    size = 28*1024
    seam = Q(4*28, 2**1024)
    lifted = Q(1024, 4**56)
    a = (1024*left - seam - lifted - high/(2-2*high))/size
    b = (1024*right + seam - low/2)/size

    import winding_paths as source

    def match(name, computed, original):
        if computed != original:
            raise ArithmeticError(f"mismatch in {name}")
        print(name, "matched", flush=True)

    match("Nine monotone sums", words, source.monotone_sums())
    match("Walk counts through length 192", walks, dict(source.filtered_walks(28, 192)))
    blocks = source.blocks(19)
    match("Twenty one-descent sums", one,
          [source.single_descent(28, t, blocks) for t in range(20)])
    match("Both winding probabilities", (low, high), source.probabilities())
    match("Column pressure grid", (left, right), source.data()[28])
    lo, hi = (a*10**30)//1, -((-b*10**30)//1)
    line = f"Height 28 path interval [0.{lo:030d}, 0.{hi:030d}]\n"
    match("Rounded interval", line, Path("expected-paths.txt").read_text())


if __name__ == "__main__":
    audit(sys.argv[1])
