"""Exact integer-set cover replay for four entries. See four.md.

Run from problems/ev with python3 -B -m verification.four_cover.
Requires the isl shared library. No fleet or template search.
"""
import ctypes as C
from ctypes.util import find_library
import json
from pathlib import Path
import sys

from preview import requirements


# The isl operations below consume input sets unless indicated otherwise.
library = find_library('isl')
if not library:
    raise SystemExit("This optional replay requires libisl (tested with libisl23)")
lib = C.CDLL(library)
P, I = C.c_void_p, C.c_int
SET_DIM = 3  # isl_dim_set


def checked(value, function, args):
    if value is None or value < 0:
        raise RuntimeError(function.__name__ + " failed")
    return value


def bind(name, result, *args):
    function = getattr(lib, 'isl_' + name)
    function.restype, function.argtypes = result, args
    if result in (P, I):
        function.errcheck = checked
    return function


ctx = bind('ctx_alloc', P)()
release_ctx = bind('ctx_free', None, P)
read = bind('set_read_from_str', P, P, C.c_char_p)
copy = bind('set_copy', P, P)
free = bind('set_free', None, P)
intersect = bind('set_intersect', P, P, P)
subtract = bind('set_subtract', P, P, P)
project = bind('set_project_out', P, P, I, C.c_uint, C.c_uint)
extend = bind('set_add_dims', P, P, I, C.c_uint)
empty = bind('set_is_empty', I, P)  # borrows
sample = bind('set_sample_point', P, P)
free_point = bind('point_free', None, P)
contains = bind('set_contains_point', I, P, P)  # borrows both
count = bind('set_n_basic_set', I, P)
subset = bind('set_is_subset', I, P, P)
callback = C.CFUNCTYPE(I, P, P)
foreach = bind('set_foreach_basic_set', I, P, callback, P)
from_basic = bind('set_from_basic_set', P, P)
version = bind('version', C.c_char_p)

TARGET = 'abcmdefl'
ALL = TARGET + 'xyzwprthi'


def region(rule, names=ALL):
    return read(ctx, ('{[' + ','.join(names) + '] : ' + rule + '}').encode())


def pieces(x):
    """A union, possibly overlapping. Transfer ownership of each component."""
    if count(x) <= 1:
        return [x]
    items = []

    @callback
    def collect(basic, _):
        try:
            items.append(from_basic(basic))
            return 0
        except Exception:
            return -1

    foreach(x, collect, None)
    free(x)
    return items


def necessary(wide=False):
    """A superset of seven-row cases admitting no six-row realization."""
    first = 'a<d' if wide else '2a<d'
    yield f'2<=a<b<c<m and {first} and d+2<=e<f<l and b<e and c<f and m<l'
    yield 'e+2<=h<=l+2 and f+2<=i<=l+2'
    yield ('1<=x<d and 1<=y<e and 1<=z<f and 1<=w<l and '
           '2<=p<=h-2 and 2<=r<=i-2 and 2<=t<=l')
    yield 'w=t+m-2'  # Choose the orientation of the final pair.
    yield 'y=p+b-2 or e-y=h-p+b-2'
    yield 'z=r+c-2 or f-z=i-r+c-2'
    jobs = [('d','x'), ('e','y'), ('f','z'), ('l','w'),
            ('h','p'), ('i','r'), ('l+2','t')]
    # Check both orders except where the horizon or first deadline rules
    # one out. A different partner attaining b, c or m would save a row.
    for j, (D, X) in enumerate(jobs[:-1]):
        for k, (H, Y) in enumerate(jobs[1:], 1):
            if j == k or (j, k) in ((1,4), (2,5), (3,6)):
                continue
            options = [f'{H}<={D}+1']
            if k <= 3:
                options += [f'{Y}=1', f'{Y}={H}-1']
            for n, (K, E) in enumerate(zip('abcm', 'defl')):
                if j < 4 and n != j:
                    continue
                if j >= 4 and n < 2:  # h,i both exceed e
                    continue
                offset = 1 if 1 <= j <= 3 else 2
                options.append(f'({D}<={E} and ({X}-{Y}+{offset}>={K} or '
                               f'{D}-{X}-({H})+{Y}+{offset}>={K}))')
            yield ' or '.join(options)


def index(first, second):
    d, a = first
    h, b = second
    if h >= d+2 and a < d and 2 <= b <= h-2:
        return max(1, 2+a-b, 2+d-a-h+b)
    return None


def audit_template(poly, times, demands, wide):
    """Check the whole unprojected family via differences of demands."""
    names = TARGET+demands
    domain = intersect(copy(poly), region(next(necessary(wide)), names))

    def implies(rule):
        check = region(rule, names)
        ok = subset(domain, check)
        free(check)
        return ok

    rows = list(zip(times, demands))
    if empty(domain) or not implies(' or '.join(f'({h})=l+2' for h in times)):
        raise ArithmeticError("empty family or missing horizon")
    for j, (d, a) in enumerate(rows):
        if not implies(f'1<={a}<({d})<=l+2'):
            raise ArithmeticError("invalid family row")
        covered = []
        for n, (h, b) in enumerate(rows):
            if j == n:
                continue
            eligible = f'({h})-({d})>=2 and 2<={b}<=({h})-2'
            # K <= k exactly when the demand difference lies in this band.
            delta, gap = f'({b}-{a})', f'(({h})-({d}))'
            if j < 4:
                k = 'abcm'[j]
                covered.append(f'({eligible} and 2-{k}<={delta}<={gap}+{k}-2)')
            # For each potential early deadline, rule out K below the
            # first target index whose deadline reaches that far.
            bad = [f'({d})>l']
            for left, k in zip('0def', 'abcm'):
                bad.append(f'({left}<({d}) and 2-{k}<{delta}<{gap}+{k}-2)')
            if not implies(f'not ({eligible} and ({" or ".join(bad)}))'):
                raise ArithmeticError("undominated event in template")
        if j < 4 and not implies(' or '.join(covered)):
            raise ArithmeticError("missing listed event in template")
    free(domain)


def template(fleet, wide=False):
    """Lift a concrete fleet to sufficient inequalities on target coordinates."""
    events = requirements(fleet)
    if len(events) != 4 or len(fleet) > 6 or max(fleet)[0] != events[-1][1]+2:
        raise ValueError(fleet)
    indices, deadlines = zip(*events)
    rows, extra = [], list(fleet)
    for k, d in events:
        first = next(x for x in extra if x[0] == d and
                     any(index(x, y) == k for y in fleet))
        rows.append(first)
        extra.remove(first)
    rows.extend(extra)
    # Additional deadlines follow the nearest target deadline at fixed offset.
    times = list('defl')
    for h, _ in extra:
        times.append(min((abs(h-v), f'{name}{h-v:+d}')
                         for v, name in zip(deadlines, 'defl'))[1])
    demands = 'xyzwpt'[:len(rows)]
    rules = []
    witnessed = set()
    for j, ((d, a), D, X) in enumerate(zip(rows, times, demands)):
        rules.append(f'1<={X}<({D})')
        if j >= 4:
            rules.append(f'({D})<=l+2')
        for n, ((h, b), H, Y) in enumerate(zip(rows, times, demands)):
            if j == n:
                continue
            if h < d+2:
                rules.append(f'({H})<=({D})+1')
                continue
            if b in (1, h-1):
                rules.append(f'{Y}=1' if b == 1 else f'{Y}=({H})-1')
                continue
            p = next(p for p, end in enumerate(deadlines) if end >= d)
            k = indices[p]
            actual = index((d, a), (h, b))
            if actual is None or actual < k or k < 2:
                raise ValueError("invalid seed comparison")
            rules.append(f'({D})<={"defl"[p]}')
            exact = j < 4 and actual == k
            term = f'2+{X}-{Y}' if a >= b else f'2+({D})-{X}-({H})+{Y}'
            rules.append(term + ('=' if exact else '>=') + 'abcm'[p])
            if exact:
                witnessed.add(j)
                rules.extend([f'({H})>=({D})+2', f'2<={Y}<=({H})-2'])
    if witnessed != set(range(4)):
        raise ValueError("missing witness")
    poly = region(' and '.join(rules), TARGET+demands)
    audit_template(poly, times, demands, wide)
    return extend(project(poly, SET_DIM, 8, len(demands)), SET_DIM, 9)


def check_cover(covers, wide=False):
    """Yield each uncovered point, accepting one additional region on resume.

    Fixed replay stops immediately at the first such point. The separate
    discovery tool can continue from it. This generator owns the sets.
    """
    clauses = [region(rule) for rule in necessary(wide)]
    root = copy(clauses[0])
    for guard in clauses[1:7]:
        root = intersect(root, copy(guard))
    pending = [(root, tuple(range(7, len(clauses))))]
    used = set()
    visited = 0
    while pending:
        current, guards = pending.pop()
        if count(current) > 1:
            pending.extend((part, guards) for part in reversed(pieces(current)))
            continue
        visited += 1
        if empty(current):
            free(current)
            continue
        # Sampling only chooses the next exact operation on the whole region.
        point = sample(copy(current))
        match = next((j for j in reversed(range(len(covers)))
                      if contains(covers[j], point)), None)
        bad = None
        if match is None:
            bad = next((i for i in guards if not contains(clauses[i], point)), None)
            if bad is None:
                extra = yield point
                if not contains(extra, point):
                    raise ArithmeticError("additional region missed point")
                match = len(covers)
                covers.append(extra)
        if match is not None:
            used.add(match)
            pending.append((subtract(current, copy(covers[match])), guards))
        else:
            pending.append((intersect(current, copy(clauses[bad])),
                            tuple(i for i in guards if i != bad)))
        free_point(point)
    for item in clauses + covers:
        free(item)
    return visited, len(used)


def verify(fleets, wide=False):
    replay = check_cover([template(fleet, wide) for fleet in fleets], wide)
    try:
        next(replay)
    except StopIteration as done:
        visited, used = done.value
        print(f"Empty remainder after {visited} regions, {used} of {len(fleets)} templates used")
        return
    raise ArithmeticError("uncovered possible counterexample")


if __name__ == '__main__':
    print(version().decode().strip(), flush=True)
    data = json.loads(Path(__file__).with_name('four_fleets.json').read_text())
    if sys.argv[1:] == ['--reduced']:
        ids = json.loads(Path(__file__).with_name('four_subset.json').read_text())
        verify([data[i] for i in ids], wide=True)
    elif not sys.argv[1:]:
        verify(data)
    else:
        raise SystemExit("expected no arguments or --reduced")
    release_ctx(ctx)
