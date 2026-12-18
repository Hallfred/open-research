"""Finite-memory path trees from turn words of simple honeycomb cycles."""
from fractions import Fraction as Q

from support import upper_certificate


def cycles(limit):
    """Yield forbidden turn words, normalized to first axis 0 and turn +."""
    origin = (0,0,0)
    path = {origin,(1,0,0)}

    def walk(point, axis, word):
        # Even an unrestricted cubic-grid walk needs this many return steps.
        if len(word)+1+sum(map(abs,point)) > limit:
            return
        for turn in ('01' if word else '1'):
            direction = (axis + (1 if turn=='1' else -1))%3
            v = list(point)
            v[direction] += 1 if len(word)%2 else -1
            v = tuple(v)
            if v == origin:
                yield word+turn
            elif v not in path:
                path.add(v)
                yield from walk(v,direction,word+turn)
                path.remove(v)

    yield from walk((1,0,0),0,'')


MIRROR = str.maketrans('01','10')


def canonical(word):
    return word.translate(MIRROR) if word.startswith('0') else word


def cycle_graph(limit):
    """Track the longest suffix that could still complete a forbidden word."""
    if limit < 2:
        raise ValueError("backtracking must be forbidden")
    forbidden = set(cycles(limit))
    prefixes = {w[:j] for w in forbidden for j in range(len(w))}
    prefixes.add('')
    names = sorted(prefixes,key=lambda w:(len(w),w))
    ids = {w:i+1 for i,w in enumerate(names)}
    rows = [[1]*3]  # root to first edge, before any turn
    for w in names:
        children = []
        for turn in '01':
            s = canonical(w+turn)
            while s not in forbidden and s not in prefixes:
                s = canonical(s[1:])
            if s not in forbidden:
                children.append(ids[s])
        rows.append(children)
    return rows


def quotient(rows):
    """Identify states whose unordered child trees agree at every depth."""
    classes = [0]*len(rows)
    while True:
        ids = {}
        refined = []
        for row in rows:
            key = tuple(sorted(classes[j] for j in row))
            refined.append(ids.setdefault(key,len(ids)))
        if classes == refined:
            return [list(key) for key in ids], classes
        classes = refined


UPPER_24 = Q(7774,1000)
LOWER_24 = Q(7772,1000)


def exclude_bound(rows, bound, steps, scale):
    """Disprove feasibility for this finite-memory tree by rounding down."""
    if not rows or not rows[0] or bound <= 0 or steps < 1 or scale < 1:
        raise ValueError("invalid certificate parameters or state graph")
    if any(len(row) > 2 for row in rows[1:]):
        raise ValueError("nonroot state has more than two children")
    if any(not isinstance(child, int) or not 0 <= child < len(rows)
           for row in rows for child in row):
        raise ValueError("invalid state reference")
    num, den = bound.numerator, bound.denominator
    pairs = [tuple((row+[0,0])[:2]) for row in rows[1:]]
    lower = [0]*len(rows)
    target = den*scale**2
    for _ in range(steps):
        if any(lower[a]+lower[b]>=scale for a,b in pairs):
            return
        lower = [0]+[target//(num*(scale-lower[a]-lower[b])) for a,b in pairs]
        if sum(lower[j] for j in rows[0])>scale:
            return
    raise ArithmeticError("inconclusive lower iteration")


def check_cycles():
    rows = cycle_graph(24)
    reduced,_ = quotient(rows)
    if (len(rows),len(reduced))!=(36937,29759):
        raise ArithmeticError("unexpected state counts")
    upper_certificate(reduced,UPPER_24,600,10**8)
    exclude_bound(reduced,LOWER_24,300,10**8)
    return UPPER_24
