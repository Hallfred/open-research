"""Alternative four-entry replay. Standard Python plus the Z3 executable."""
from itertools import permutations
import json
import os
from pathlib import Path
import subprocess

# Affine forms for the four decision times, four deadlines and a constant.
NAMES = 'abcdDEFL'


class Form(tuple):
    def __neg__(self):
        return Form(-x for x in self)

    def __add__(self, other):
        if isinstance(other, int):
            return Form((*self[:-1], self[-1]+other))
        return Form(a+b for a, b in zip(self, other, strict=True))

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __str__(self):
        terms = []
        for n, name in zip(self, NAMES+'1'):
            terms.extend([name if n > 0 else f'(- {name})'] * abs(n))
        return '(+ 0 ' + ' '.join(terms) + ')' if terms else '0'


K = [Form(int(i == j) for i in range(9)) for j in range(4)]
D = [Form(int(i == j) for i in range(9)) for j in range(4, 8)]
ZERO = K[0]-K[0]


def conjunction(items):
    return '(and ' + ' '.join(items) + ')'


def domain():
    return conjunction([f'(< 1 {K[0]} {K[1]} {K[2]} {K[3]})',
                        f'(< {D[0]+1} {D[1]} {D[2]} {D[3]})'] +
                       [f'(< {k} {d})' for k, d in zip(K, D)])


def allowed(times, charges, i, j):
    return f'(and (>= (- {times[j]} {times[i]}) 2) (<= 2 {charges[j]} (- {times[j]} 2)))'


def band(times, charges, i, j, k):
    # For an eligible pair, decision index at most k.
    return (f'(<= (- 2 {k}) (- {charges[j]} {charges[i]}) '
            f'(+ (- {times[j]} {times[i]}) {k} (- 2)))')


def valid(times, charges, private):
    """Check the list directly. In the seven-row case require unique suffix partners."""
    clauses = []
    for h, x in zip(times, charges):
        clauses.append(f'(and (< 0 {x} {h}) (<= {h} {D[3]+2}))')
    for i, j in permutations(range(len(times)), 2):
        # No event at a deadline past the last entry. Each time the early
        # deadline passes a listed deadline, the next index becomes binding.
        required = [f'(<= {times[i]} {D[3]})']
        for lower, k in zip([0]+D[:-1], K, strict=True):
            required.append(f'(=> (> {times[i]} {lower}) (not {band(times, charges, i, j, k-1)}))')
        if private and 1 <= i <= 3 and j != i+3:
            required.append(f'(not {band(times, charges, i, j, K[i])})')
        clauses.append(f'(=> {allowed(times, charges, i, j)} {conjunction(required)})')
    for i in range(4):
        choices = [i+3] if private and i else range(len(times))
        hits = [f'(and {allowed(times, charges, i, j)} {band(times, charges, i, j, K[i])})'
                for j in choices if i != j]
        clauses.append('(or ' + ' '.join(hits) + ')')
    return conjunction(clauses)


def family(jobs):
    """Build edges (i,j,w) meaning demand[j] <= demand[i] + w."""
    if not 5 <= len(jobs) <= 6 or any(not 1 <= x < d for d, x in jobs):
        raise ValueError(jobs)
    events = {}
    for (d, x), (h, b) in permutations(jobs, 2):
        if h >= d+2 and 2 <= b <= h-2:
            k = 1 + max(0, 1-(b-x), (b-x)-(h-d)+1)
            events[d] = min(events.get(d, d), k)
    targets = sorted((d, k) for d, k in events.items()
                     if all(t > k for h, t in events.items() if h > d))
    if len(targets) != 4 or targets[0][1] < 2:
        raise ValueError(jobs)
    # Move one generating row per deadline into the first four positions.
    pool = sorted(map(tuple, jobs))
    rows = []
    for d, k in targets:
        row = next((e, x) for e, x in pool if e == d and any(
            h >= d+2 and 2 <= b <= h-2 and 2-k <= b-x <= h-d+k-2
            for h, b in jobs))
        rows.append(row)
        pool.remove(row)
    times = list(D)
    for h, _ in pool:
        j = min(range(4), key=lambda j: abs(h-targets[j][0]))
        times.append(D[j]+(h-targets[j][0]))
    rows.extend(pool)
    # Node -1 has demand zero.
    edges = set()
    limits = {D[-1]+2-t for t in times}
    for i, t in enumerate(times):
        edges.add((i, -1, ZERO-1))
        edges.add((-1, i, t-1))
    for i, j in permutations(range(len(rows)), 2):
        (d, x), (h, b) = rows[i], rows[j]
        gap = times[j]-times[i]
        if h-d <= 1:
            limits.add(1-gap)
        elif b == 1:
            edges.add((-1, j, ZERO+1))
        elif b == h-1:
            edges.add((j, -1, 1-times[j]))
        else:
            p = next(n for n, (e, _) in enumerate(targets) if e >= d)
            limits.add(D[p]-times[i])
            if b <= x:
                edges.add((i, j, 2-K[p]))
            else:
                edges.add((j, i, 2-gap-K[p]))
            if i < 4 and (b-x in (2-targets[p][1], h-d+targets[p][1]-2)):
                limits.add(gap-2)
                edges.update(((j, -1, ZERO-2), (-1, j, times[j]-2),
                              (i, j, gap+K[p]-2), (j, i, K[p]-2)))
    return times, edges, limits


def eliminate(edges, limits):
    """Exact integer elimination. Save upper bounds for reconstruction."""
    edges, limits = set(edges), set(limits)
    stack = []
    while edges:
        ins, outs = {}, {}
        for i, j, weight in edges:
            ins.setdefault(j, []).append((i, weight))
            outs.setdefault(i, []).append((j, weight))
        # Opposite bounds of equal magnitude fix a demand. It suffices
        # to compare each remaining bound with that equality.
        def fixed(i):
            return next(((j, w) for j, w in sorted(ins[i])
                         if (i, j, -w) in edges), None)

        v = min((i for i in ins if i != -1),
                key=lambda i: (fixed(i) is None, len(ins[i])*len(outs[i]), i))
        pivot = fixed(v)
        stack.append((v, [pivot] if pivot else sorted(ins[v])))
        edges = {(i, j, w) for i, j, w in edges if v not in (i, j)}
        for i, a in ins[v]:
            for j, b in outs[v]:
                if pivot and (i, a) != pivot and (j, -b) != pivot:
                    continue
                if i == j:
                    limits.add(a+b)
                else:
                    edges.add((i, j, a+b))
    return sorted(limits), stack


def project(limits):
    return conjunction(f'(>= {w} 0)' for w in limits)


def audit(fleets):
    """Try to falsify each reconstructed family over the unbounded domain."""
    yield '(set-logic QF_LIA)'
    for name in NAMES:
        yield f'(declare-const {name} Int)'
    yield f'(assert {domain()})'
    for jobs in fleets:
        times, edges, limits = family(jobs)
        constraints, stack = eliminate(edges, limits)
        yield '(push)'
        yield f'(assert {project(constraints)})'
        names = {-1: '0'}
        for i, bounds in reversed(stack):
            # Demand i is the minimum of all its upper bounds.
            options = [f'(+ {names[j]} {w})' for j, w in bounds]
            name = f'job{i}'
            names[i] = name
            yield f'(declare-const {name} Int)'
            for option in options:
                yield f'(assert (<= {name} {option}))'
            yield '(assert (or ' + ' '.join(f'(= {name} {u})' for u in options) + '))'
        yield '(check-sat)'
        charges = [names[i] for i in range(len(times))]
        yield f'(assert (not {valid(times, charges, False)}))'
        yield '(check-sat)'
        yield '(pop)'


def premise():
    times = D+['h', 'i', D[-1]+2]
    yield '(set-logic QF_LIA)'
    for name in NAMES+'hiuvwxyzt':
        yield f'(declare-const {name} Int)'
    yield f'(assert {domain()})'
    yield f'(assert {valid(times, "uvwxyzt", True)})'


def exclusions(fleets):
    for jobs in fleets:
        _, edges, limits = family(jobs)
        constraints, _ = eliminate(edges, limits)
        yield f'(not {project(constraints)})'


def cover(fleets):
    yield from premise()
    yield '(check-sat)'
    for formula in exclusions(fleets):
        yield f'(assert {formula})'
    yield '(check-sat)'


def omissions(fleets):
    """Leave one family out at a time. A satisfiable remainder detects the omission."""
    yield from premise()
    for i, formula in enumerate(exclusions(fleets)):
        yield f'(declare-const use{i} Bool)'
        yield f'(assert (=> use{i} {formula}))'
    for i in range(len(fleets)):
        active = ' '.join(f'use{j}' for j in range(len(fleets)) if j != i)
        yield f'(check-sat-assuming ({active}))'


def solve(script, expected):
    result = subprocess.run([os.environ.get('Z3', 'z3'), '-in', '-smt2'],
                            input='\n'.join(script), text=True, capture_output=True)
    if result.returncode or result.stdout.split() != expected or result.stderr:
        raise RuntimeError((result.returncode, result.stdout[:500], result.stderr[:500]))


if __name__ == '__main__':
    fleets = json.loads(Path(__file__).with_name('four_fleets.json').read_text())
    solve(audit(fleets), ['sat', 'unsat']*len(fleets))
    print(f'Validated {len(fleets)} symbolic demand constructions')
    solve(cover(fleets), ['sat', 'unsat'])
    print('Seven-row conditions satisfiable, uncovered remainder unsatisfiable')
    ids = json.loads(Path(__file__).with_name('four_subset.json').read_text())
    small = [fleets[i] for i in ids]
    solve(cover(small), ['sat', 'unsat'])
    solve(omissions(small), ['sat']*len(small))
    print(f'{len(small)} families suffice, every single omission leaves a gap')
