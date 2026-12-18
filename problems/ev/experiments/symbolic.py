"""Minimum fleets by integer inequalities. See inverse.md. Outside replay.

Run from problems/ev with python3 -B -m experiments.symbolic.
All external jobs use (deadline, demand). No forward pair solver is called.
"""
from itertools import product
from math import gcd


# An affine form is a tuple of coefficients followed by its constant.
# Every inequality is written form >= 0.
def _diff(x, y, offset=0):
    row = tuple(a-b for a, b in zip(x, y))
    return row[:-1] + (row[-1]+offset,)


def _value(row, point):
    return row[-1] + sum(a*x for a, x in zip(row, point))


def _binary(rows, bound):
    """Exact fallback on 0..bound via low-bit transitions with merged states."""
    n = len(rows[0])-1
    states = {tuple(row[-1] for row in rows): (0,)*n}
    for j in range(bound.bit_length()):
        children = {}
        for bits in product((0, 1), repeat=n):
            dots = tuple(sum(a*b for a, b in zip(row, bits)) for row in rows)
            for state, point in states.items():
                target = tuple((c+dot)//2 for c, dot in zip(state, dots))
                if target not in children:
                    children[target] = tuple(x+(b << j) for x, b in zip(point, bits))
        states = children
    # Explicit box inequalities are among the input rows or their projections.
    return next((x for state, x in states.items() if min(state) >= 0), None)


def _point(rows, n, bound):
    """Project one integer variable exactly when one side has unit coefficients."""
    reduced = {}
    for row in rows:
        key = row[:-1]
        divisor = gcd(*key)
        if not divisor:
            if row[-1] < 0:
                return None
            continue
        if divisor > 1:
            key = tuple(x//divisor for x in key)
        c = row[-1]//divisor
        if key not in reduced or c < reduced[key]:
            reduced[key] = c
    if not n:
        return ()
    rows = [key+(c,) for key, c in reduced.items()]
    choices = []
    for i in range(n):
        col = [row[i] for row in rows]
        if min(col) >= -1 or max(col) <= 1:
            choices.append((sum(a > 0 for a in col)*sum(a < 0 for a in col), i))
    if not choices:
        return _binary(rows, bound)
    _, i = min(choices)
    pos, neg, rest = [], [], []
    for row in rows:
        a, other = row[i], row[:i]+row[i+1:]
        if a > 0:
            pos.append((a, other))
        elif a < 0:
            neg.append((-a, other))
        else:
            rest.append(other)
    for a, lo in pos:
        for b, hi in neg:
            rest.append(tuple(b*l+a*h for l, h in zip(lo, hi)))
    point = _point(rest, n-1, bound)
    if point is None:
        return None
    x = max(-(_value(lo, point)//a) for a, lo in pos)
    return point[:i] + (x,) + point[i:]


def _fixed_size(target, horizon, count):
    q = len(target)
    extra = count-q-1
    n = count+extra

    def const(c):
        return (0,)*n+(c,)

    def var(i):
        return (0,)*i+(1,)+(0,)*(n-i)

    zero, end = const(0), const(horizon)
    base = []
    for i in range(n):
        base.extend((var(i), _diff(end, var(i))))

    # The first q rows witness the prescribed deadlines. The final row
    # has deadline T. Intervening rows must serve as late partners.
    deadlines = [const(d) for _, d in target]+[var(count+i) for i in range(extra)]+[end]
    jobs = [(d, var(i), _diff(d, var(i))) for i, d in enumerate(deadlines)]
    for i, (d, a, u) in enumerate(jobs):
        if i < q:
            base.extend((_diff(a, zero, -1), _diff(u, zero, -1)))
        elif i == count-1:
            base.extend((_diff(a, zero, -1), u))
        else:
            base.extend((_diff(a, zero, -2), _diff(u, zero, -2),
                         _diff(d, deadlines[0], -2), _diff(deadlines[i+1], d)))

    # Each clause is an OR of alternatives, each a tuple of inequalities.
    clauses = []
    for i, (k, _) in enumerate(target):
        d, a, u = jobs[i]
        clauses.append([(_diff(h, d, -2), _diff(b, zero, -2), _diff(v, zero, -2),
                         _diff(b, a, k-2), _diff(v, u, k-2))
                        for h, b, v in jobs[i+1:]])

    for i, (d, a, u) in enumerate(jobs[:-1]):
        for j, (h, b, v) in enumerate(jobs):
            if i == j:
                continue
            allowed = [(_diff(d, h, 1),), (_diff(zero, b, 1),), (_diff(zero, v, 1),)]
            for k, deadline in target:
                within = _diff(const(deadline), d)
                if k == 1:
                    allowed.append((within,))
                else:
                    allowed.extend(((within, _diff(a, b, 2-k)),
                                    (within, _diff(u, v, 2-k))))
            clauses.append(allowed)

    # Eliminate constant tests and enforce any forced alternatives up front.
    pending = []
    for clause in clauses:
        options = set()
        for option in clause:
            if not any(not any(row[:-1]) and row[-1] < 0 for row in option):
                options.add(tuple(row for row in option if any(row[:-1])))
        if not options:
            return None
        if () in options:
            continue
        if len(options) == 1:
            base.extend(options.pop())
        else:
            pending.append(sorted(options))
    pending.sort(key=len)

    def solve(rows):
        point = _point(rows, n, horizon)
        if point is None:
            return None
        for clause in pending:
            if not any(all(_value(row, point) >= 0 for row in option)
                       for option in clause):
                for option in clause:
                    result = solve(rows+list(option))
                    if result is not None:
                        return result
                return None
        return tuple(sorted((_value(d, point), _value(a, point)) for d, a, _ in jobs))

    return solve(base)


def realize(target, horizon):
    """Search in increasing size, using the witness compression bound."""
    target = tuple(target)
    if (type(horizon) is not int or horizon < 1 or
            any(type(k) is not int or type(d) is not int or
                not 1 <= k < d <= horizon-2 for k, d in target) or
            any(k >= t or d >= h for (k, d), (t, h) in zip(target, target[1:]))):
        raise ValueError("invalid horizon or requirement list")
    q = len(target)
    upper = q+1 if q <= 2 else 2*q - int(target[1][1] == target[0][1]+1)
    for count in range(q+1, upper+1):
        result = _fixed_size(target, horizon, count)
        if result is not None:
            return result
    return None


if __name__ == "__main__":
    for events, horizon in [
            (((2, 4), (3, 6), (5, 7)), 9),
            (((3, 5), (5, 7), (7, 8)), 10),
            (((3, 5), (5, 7), (7, 8)), 11),
            (((2, 5), (3, 7), (5, 8)), 10**40)]:
        print(events, horizon, realize(events, horizon), flush=True)
