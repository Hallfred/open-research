"""Exact bounds for the squared spectral radius of the honeycomb path tree."""
from fractions import Fraction as Q

UPPER = Q(389,50)
LOWER = Q(7753126,10**6)


def repeats_tip(word):
    """Detect a closed suffix by counting alternating steps in each axis."""
    displacement = [0,0,0]
    for i,axis in enumerate(reversed(word)):
        displacement[axis] += 1 if i%2 == 0 else -1
        if not any(displacement):
            return True
    return False


def canonical(word):
    """Relabel the first two distinct axes 0,1, and the remaining one 2."""
    a,b = word[:2]
    labels = {a:0, b:1, 3-a-b:2}
    return tuple(labels[x] for x in word)


def suffix_graph(memory):
    """All simple suffixes modulo permutation, with child multiplicities."""
    if memory < 2:
        raise ValueError("need two axes")
    states = [(),(0,)]
    ids = {word:i for i,word in enumerate(states)}
    rows = [[1,1,1]]
    cursor = 1
    while cursor < len(states):
        children = []
        for axis in range(3):
            extended = states[cursor]+(axis,)
            if repeats_tip(extended):
                continue
            child = canonical(extended[-memory:])
            if child not in ids:
                ids[child] = len(states)
                states.append(child)
            children.append(ids[child])
        rows.append(children)
        cursor += 1
    return rows


def upper_certificate(rows, bound, steps, scale):
    """Construct fixed-precision edge weights, then check all inequalities."""
    if (not rows or not rows[0] or bound <= 0 or steps < 1 or scale < 1
            or any(not isinstance(child, int) or not 0 <= child < len(rows)
                   for row in rows for child in row)):
        raise ValueError("invalid certificate parameters or state graph")
    if any(len(row) > 2 for row in rows[1:]):
        raise ValueError("nonroot state has more than two children")
    num, den = bound.numerator, bound.denominator
    # Vertex zero is the root. Padding with its zero weight handles leaves.
    pairs = [tuple((children+[0,0])[:2]) for children in rows[1:]]
    y = [0]*len(rows)
    target = den*scale**2
    for _ in range(steps):
        y = [0]+[1+(target-1)//(num*(scale-y[a]-y[b])) for a,b in pairs]
        if min(y[1:]) <= 0:
            raise ArithmeticError("invalid weight")
    if sum(y[j] for j in rows[0]) > scale:
        raise ArithmeticError("root inequality failed")
    for i,children in enumerate(rows[1:],1):
        gap = scale-sum(y[j] for j in children)
        if num*y[i]*gap < target:
            raise ArithmeticError(f"failed support inequality at state {i}")
    return y


def check_upper():
    rows = suffix_graph(17)
    if len(rows) != 37640:
        raise ArithmeticError("unexpected suffix count")
    upper_certificate(rows, UPPER, 230, 10**6)
    return UPPER


def check_lower(m, bound=LOWER):
    """Construct p with integral x (bound-x) p(x)^2 strictly negative."""
    if len(m) < 3 or len(m)%2 != 1 or bound <= 0:
        raise ValueError("expected an odd moment sequence and positive bound")
    n = (len(m)-1)//2
    u = [bound*a-b for a,b in zip(m[1:],m[2:])]
    rows = [u[i:i+n] for i in range(n)]
    # Make a monic polynomial orthogonal to the first n-1 monomials.
    for i in range(n-1):
        pivot = rows[i][i]
        if not pivot:
            raise ArithmeticError("singular lower-witness system")
        rows[i] = [x/pivot for x in rows[i]]
        for j in range(n-1):
            if j != i:
                rows[j] = [a-rows[j][i]*b for a,b in zip(rows[j],rows[i])]
    p = [-row[-1] for row in rows[:-1]]+[1]
    if sum(a*b*u[i+j] for i,a in enumerate(p) for j,b in enumerate(p)) >= 0:
        raise ArithmeticError("lower witness failed")
    return bound
