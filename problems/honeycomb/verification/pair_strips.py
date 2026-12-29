"""Exact strip calculations for pair-rate.md (standard library only).

Each positional width includes two buffers. Rate endpoints are integer
multiples of 1e-9 for restricted strips. See Section 6 for the limits.
"""

import argparse
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")

def cap(R, k, d):
    assert k % 2 == R % 2 == 0 and k >= 2 and (R > d >= 2)
    e = max(k, d + d % 2)
    moves = [((-1) ** i, 1) for i in range(e - k)] + [(-1, -1)] * R
    moves += [((-1) ** i, -1) for i in range(e - d)]
    moves += [(-u, -v) for u, v in reversed(moves)]
    xs, ys = ([R], [R + k])
    for i, (u, v) in enumerate(moves):
        assert (xs[-1] + i) % 2 == (ys[-1] + i) % 2 == 0
        assert max(xs[-1], xs[-1] + u) < min(ys[-1], ys[-1] + v)
        xs.append(xs[-1] + u)
        ys.append(ys[-1] + v)
    assert (xs[-1], ys[-1], len(moves) % 2) == (R, R + k, 0)
    assert min(xs) == 0 and min(ys) == d


def checks():
    a = 2 * F(3172, 10000) ** 2 / (1 - F(3172, 10000))
    assert a < F(295, 1000)
    assert F(295, 1000) ** 17 < F(1576, 100000) ** 5
    assert F(1576, 100000) < F(133893, 10 ** 6) ** 2
    assert 8 * 24 * 8 == 1536
    for d in range(2, 80):
        for k in range(2, 90, 2):
            cap(2 * (d + 3), k, d)


def step(state, i, q, b):
    """Scan one incoming then one outgoing site on a reflected row.

    Indices below L are vertical slots, L holds the horizontal edge.
    Ordinary residual masks range from 0 to q-1 (q=2 or 4).
    A through strand is -1 and a paired endpoint stores 4 + partner.
    """
    L = len(state) - 1
    a, h = (state[i], state[L])
    st = list(state)
    st[i] = st[L] = 0

    def ordinary(x):
        return 0 <= x < 4

    def bits(mask):
        for h1 in range(q):
            if h1 & mask:
                continue
            for d in range(q):
                if h1 & d:
                    continue
                for h2 in range(q):
                    if not h2 & (d | h1):
                        st[i] = d
                        st[L] = h2
                        yield tuple(st)
    if ordinary(a) and ordinary(h):
        if a & h:
            return
        yield from bits(a | h)
        if q == 4 and b <= 2 * i + 1 < 2 * L - b:
            st[i], st[L] = (4 + L, 4 + i)
            yield tuple(st)
    elif not ordinary(a) and (not ordinary(h)):
        # Reject a source merger or a new closed component.
        if a == h == -1 or a == 4 + L:
            return
        if a >= 4:
            st[a - 4] = h
        if h >= 4:
            st[h - 4] = a
        yield from bits(q - 1)
        if q == 4 and b <= 2 * i + 1 < 2 * L - b:
            st[i], st[L] = (4 + L, 4 + i)
            yield tuple(st)
    else:
        if not b <= 2 * i < 2 * i + 1 < 2 * L - b:
            return
        marker = h if ordinary(a) else a
        if (a if ordinary(a) else h) != 0:
            return
        for target in [i, L]:
            st[i] = st[L] = 0
            if marker >= 4:
                st[marker - 4] = 4 + target
            st[target] = marker
            yield tuple(st)


def mirror(x):
    m = len(x) - 1
    assert x[-1] == 0
    return tuple((4 + (m - 1) - (v - 4) if v >= 4 else v for v in reversed(x[:-1]))) + (0,)


def row_network(root, q, b):
    L = len(root) - 1
    states = {root}
    while True:
        wires = []
        s0 = states
        for i in range(L):
            a = {}
            s1 = set()
            for x in s0:
                nxt = tuple((y for y in step(x, i, q, b) if i + 1 < L or y[-1] == 0))
                if i + 1 == L:
                    nxt = tuple((mirror(y) for y in nxt))
                if nxt:
                    a[x] = nxt
                    s1.update(nxt)
            wires.append(a)
            s0 = s1
        if s0 <= states:
            break
        states |= s0
    # Intersect forward reachability with states able to return to root.
    valid = {root}
    while True:
        d = valid
        for a in reversed(wires):
            d = {x for x, targets in a.items() if any((y in d for y in targets))}
        if d <= valid:
            break
        valid |= d
    indices = {x: j for j, x in enumerate(valid)}
    # Build factored matrix-vector products backwards from the output.
    # Repeated edges are distinct configurations and keep multiplicity.
    d = indices
    layers = []
    for r, a in enumerate(reversed(wires)):
        links = {x: [d[y] for y in targets if y in d] for x, targets in a.items()}
        kept = (x for x in links if links[x])
        p = indices if r + 1 == len(wires) else {x: j for j, x in enumerate(kept)}
        layer = [None] * len(p)
        for x, j in p.items():
            layer[j] = links.get(x, [])
        layers.append(layer)
        d = p

    def matvec(v):
        for a in layers:
            v = [sum((v[s] for s in ids)) for ids in a]
        return v
    return (indices, matvec)


def rate(W, q, b, iterations=80, count=2):
    z = [0] * (W // 2 + 1)
    if q == 4:
        j = (b + 1) // 2
        assert 2 * j + 2 < W - b
        z[j] = -1
        if count == 2:
            z[j + 1] = -1
    indices, mv = row_network(tuple(z), q, b)
    v = [1] * len(indices)
    for i in range(iterations):
        p, v = (v, mv(v))
    ratios = [F(x, y) for x, y in zip(v, p)]
    return (len(v), min(ratios), max(ratios))


def solve(W, b=0):
    assert W % 2 == 0 and b >= 0 and (W - 2 * b >= 4)
    _, low, high = rate(W, 2, 0)
    states, l2, u2 = rate(W, 4, b)
    _, l1, u1 = rate(W, 4, b, count=1)

    def bracket(a, b):
        return (10**9 * a // 1, -(-10**9 * b // 1))

    pair = bracket(l2 / high**2, u2 / low**2)
    square = bracket((l1 / high**2)**2, (u1 / low**2)**2)
    relative = bracket(l2 * low**2 / u1**2, u2 * high**2 / l1**2)
    return states, pair, square, relative


def direct(W, H, b, count):
    """A separate DFS on an open slab for a specified empty ordinary seam."""
    from functools import lru_cache
    links = [0] * (W * H)

    def connect(i, j):
        links[i] |= 1 << j
        links[j] |= 1 << i
    for r in range(H):
        for x in range(W):
            i = r * W + x
            if x + 1 < W:
                connect(i, i + 1)
            if r + 1 < H and (x + r) % 2:
                connect(i, i + W)

    @lru_cache(None)
    def matching(vertices):
        if not vertices:
            return 1
        bit = vertices & -vertices
        i = bit.bit_length() - 1
        rest = vertices ^ bit
        a = matching(rest)
        adj = links[i] & rest
        while adj:
            y = adj & -adj
            adj -= y
            a += matching(rest ^ y)
        return a
    allowed = sum((1 << i for i in range(W * H) if b <= i % W < W - b))
    starts = [2 * ((b + 1) // 2 + j) for j in range(count)]

    @lru_cache(None)
    def paths(idx, here, visited):
        if here == (H - 1) * W + starts[idx]:
            if idx + 1 == len(starts):
                return matching((1 << W * H) - 1 - visited) ** 2
            s = starts[idx + 1]
            return 0 if visited & 1 << s else paths(idx + 1, s, visited | 1 << s)
        avail = links[here] & allowed & ~visited
        tot = 0
        while avail:
            y = avail & -avail
            avail -= y
            tot += paths(idx, y.bit_length() - 1, visited | y)
        return tot
    return paths(0, starts[0], 1 << starts[0])


def audit():
    cases = [(4, 4, 0), (4, 6, 0), (6, 4, 0), (6, 6, 0),
             (6, 4, 1), (8, 4, 0), (8, 4, 1), (8, 4, 2)]
    for W, H, b in cases:
        for count in [1, 2]:
            z = [0] * (W // 2 + 1)
            j = (b + 1) // 2
            for k in range(count):
                z[j + k] = -1
            indices, mv = row_network(tuple(z), 4, b)
            i = indices[tuple(z)]
            v = [0] * len(indices)
            v[i] = 1
            for r in range(H):
                v = mv(v)
            n = direct(W, H, b, count)
            assert n == v[i], (W, H, b, count, n, v[i])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("width", nargs="*", type=int, default=[4, 6, 8, 10])
    parser.add_argument("--buffer", type=int, default=0)
    args = parser.parse_args()
    checks()
    audit()
    print("Constants, 3432 excursions and 16 path-transfer checks passed.")
    print("width buffer states pair single_squared pair/single_squared (1e-9)")
    for width in args.width:
        if args.buffer < 0 or width % 2 or width - 2 * args.buffer < 4:
            parser.error("Need an even total width and at least 4 active columns.")
        print(width, args.buffer, *solve(width, args.buffer), flush=True)
