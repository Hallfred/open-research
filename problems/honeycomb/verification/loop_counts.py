"""Exact distribution of odd vertical winding cycles on 4 by n honeycomb tori.

Run with Python 3.10 or later. The default sweep covers every even width
from 4 through 20. This is a small finite check, without a limiting claim.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import product

H = 4


def _compress(edges, ports):
    """Retain only paths with two live boundary tips. Count completed cycles.

    Each bit on an edge records parity of crossings of the vertical seam.
    A path ending at an interior tip can never close into a cycle. Parallel
    edges can occur in this reduced graph and must both be counted.
    """
    adj = defaultdict(list)
    for a, b, bit in edges:
        adj[a].append((b, bit))
        adj[b].append((a, bit))
    assert all(len(row) <= 2 for row in adj.values())
    links = []
    cycles = odd = 0
    while adj:
        stack = [next(iter(adj))]
        parity = 0
        tips = []
        while stack:
            a = stack.pop()
            if a not in adj:
                continue
            neighbors = adj.pop(a)
            if len(neighbors) == 1:
                tips.append(a)
            for b, bit in neighbors:
                if b in adj:
                    parity ^= bit
                    stack.append(b)
        if not tips:
            cycles += 1
            odd += parity
        elif all(x in ports for x in tips):
            a, b = sorted(ports[x] for x in tips)
            links.append((a, b, parity))
    return tuple(sorted(links)), cycles, odd


# At a gluing, the middle H labels become internal and the last H slide left.
_PORTS = {j: j for j in range(H)} | {2*H+j: H+j for j in range(H)}


def _pieces():
    """All edge multiplicities on one vertical pair with four horizontal stubs."""
    for vertical in range(3):
        pairs = [(i, j) for i in range(3) for j in range(3) if i+j+vertical <= 2]
        for (a, b), (c, d) in product(pairs, repeat=2):
            tips = int(a+b+vertical == 1) + int(c+d+vertical == 1)
            yield (a, c), (b, d), vertical, tips


@cache
def _columns(phase):
    result = defaultdict(Counter)
    for column in product(_pieces(), repeat=H//2):
        left, right = [0]*H, [0]*H
        edges = []
        tips = 0
        for k, (incoming, outgoing, v, t) in enumerate(column):
            tips += t
            a, b = 2*k+phase, (2*k+phase+1) % H
            left[a], left[b] = incoming
            right[a], right[b] = outgoing
            if v == 1:
                edges.append((H+a, H+b, int(a == H-1)))
        for j in range(H):
            if left[j] == 1:
                edges.append((j, H+j, 0))
            if right[j] == 1:
                edges.append((H+j, 2*H+j, 0))
        links, cycles, _ = _compress(edges, _PORTS)
        assert cycles == 0
        # Handshaking makes the parity of the tip count a boundary observable.
        assert (tips - left.count(1) - right.count(1)) % 2 == 0
        result[tuple(left)][tuple(right), links] += 1 << (tips//2)
    return result


@cache
def _join(old, new):
    return _compress(old + tuple((i+H, j+H, bit) for i, j, bit in new), _PORTS)


@cache
def _close(links):
    edges = links + tuple((j, H+j, 0) for j in range(H))
    return _compress(edges, {})[1:]


@cache
def _step(phase, current):
    left, old = current
    choices = Counter()
    for (right, new), count in _columns(phase)[left].items():
        links, cycles, odd = _join(old, new)
        tip_bit = (left.count(1) + right.count(1)) % 2
        choices[(right, links), odd, tip_bit] += count << cycles
    return tuple((state, odd, count, bit)
                 for (state, odd, bit), count in choices.items())


def _seams():
    """Even translations and y -> 1-y preserve the brick wall and winding parity."""
    perms = [[(i+j) % H for i in range(H)] for j in range(0, H, 2)]
    perms += [[(j-i) % H for i in range(H)] for j in range(1, H, 2)]
    for x in product(range(3), repeat=H):
        orbit = {tuple(x[j] for j in p) for p in perms}
        if x == min(orbit):
            yield x, len(orbit)


def distributions(max_width=20):
    """Map n to counts by W for ordered pairs of unit-weight matchings.

    Forget colours. Doubled edges are forced. Single edges form paths and
    even cycles, each with two alternating colourings. Pay a factor 2 per
    cycle and one per pair of degree-one vertices. The latter carry is one
    bit because the tip parity is fixed by the seam and current stub list.
    """
    if max_width < 4 or max_width % 2:
        raise ValueError("Require even width at least 4")
    # Store the polynomial at z=2**stride. A matching is specified by one
    # of <=4 choices on each black vertex. There are <=2**(2*H*n) pairs.
    stride = 2*H*max_width+1
    total = defaultdict(int)
    for seam, multiplicity in _seams():
        dp = dict(_columns(0)[seam])
        for i in range(1, max_width):
            new = defaultdict(int)
            for state, ways in dp.items():
                carry = (seam.count(1) + state[0].count(1)) % 2
                for future, odd, count, bit in _step(i % 2, state):
                    new[future] += (ways*count) << (stride*odd + carry*bit)
            dp = new
            if i >= 3 and i % 2:
                for (end, links), ways in dp.items():
                    if end == seam:
                        cycles, odd = _close(links)
                        total[i+1] += (ways*multiplicity) << (stride*odd + cycles)
    mask = (1 << stride)-1
    counts = {}
    for n, packed in total.items():
        # A winding cycle has >=H vertical and >=H horizontal edges.
        assert packed >> ((n//2+1)*stride) == 0
        counts[n] = tuple((packed >> (k*stride)) & mask for k in range(n//2+1))
    return counts


def _single_counts(height, width):
    """Independent one-layer integer trace with all starting masks packed."""
    dim = 1 << height
    stride = 2*height*width+1
    # Fixed start and end masks leave fewer than 2*height*width other edges.
    vector = [1 << (i*stride) for i in range(dim)]
    result = {}
    for col in range(width):
        pairs = [(1 << i) | (1 << ((i+1) % height)) for i in range(col % 2, height, 2)]
        free = [sum(not (p & mask) for p in pairs) for mask in range(dim)]
        new = [0]*dim
        for end in range(dim):
            allow = (dim-1) ^ end
            start = allow
            while True:
                new[end] += vector[start] << free[start | end]
                if not start:
                    break
                start = (start-1) & allow
        vector = new
        if col >= 3 and col % 2:
            result[col+1] = sum((v >> (i*stride)) & ((1 << stride)-1)
                                for i, v in enumerate(vector))
    return result


def check(max_width=20):
    """Check total count and void probability independently for every width."""
    counts = distributions(max_width)
    single = _single_counts(H, max_width)
    lifted = _single_counts(2*H, max_width)
    assert counts[4] == (125522208, 97024, 32)
    assert set(counts) == set(range(4, max_width+1, 2))
    print("N   P(W=0)         E[W]           E[W(W-1)]       E[W(W-1)]/E[W]^2")
    for n, row in counts.items():
        total = sum(row)
        assert total == single[n]**2
        assert row[0] == lifted[n]
        void = Fraction(row[0], total)
        mean = Fraction(sum(i*c for i, c in enumerate(row)), total)
        f2 = Fraction(sum(i*(i-1)*c for i, c in enumerate(row)), total)
        print(f"{n:2d}  {float(void):.10f}   {float(mean):.10f}   "
              f"{float(f2):.10e}   {float(f2/mean**2):.10f}")
    print(f"Counts for N={max_width}, W=0 through {max_width//2}")
    print(*counts[max_width], sep="\n")


if __name__ == "__main__":
    check()
