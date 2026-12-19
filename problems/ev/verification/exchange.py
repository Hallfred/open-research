"""One-row exchanges for five requirements. Emit quantifier-free integer SMT."""
from itertools import permutations


def both(terms):
    return '(and ' + ' '.join(terms) + ')'


def either(terms):
    return '(or ' + ' '.join(terms) + ')'


# A job has (deadline, demand, idle count). All three are SMT terms.
def eligible(row, later):
    d, _, _ = row
    h, b, v = later
    return f'(and (>= {h} (+ {d} 2)) (>= {b} 2) (>= {v} 2))'


def differences(row, later):
    return [f'(+ 2 (- {x} {y}))' for x, y in zip(row[1:], later[1:])]


def hit(row, later, k):
    # Together with safety at this listed deadline, K <= k gives equality.
    terms = [f'(<= {t} {k})' for t in differences(row, later)]
    return both([eligible(row, later)] + terms)


def safe(row, later, target):
    # Every actual event is dominated by at least one retained entry.
    demand, idle = differences(row, later)
    choices = either(f'(and (<= {row[0]} {d}) (or (>= {demand} {k}) (>= {idle} {k})))'
                     for k, d in target)
    return f'(=> {eligible(row, later)} {choices})'


def instance(n):
    rows = [(f'd{i}', f'x{i}', f'u{i}') for i in range(2*n-1)]
    target = [(f'k{i}', rows[i][0]) for i in range(n)]
    return rows, target


def premise(n):
    rows, target = instance(n)
    yield '(set-logic QF_LIA)'
    for d, x, u in rows:
        for name in (d, x, u):
            yield f'(declare-const {name} Int)'
        yield f'(assert (and (> {x} 0) (> {u} 0) (= {d} (+ {x} {u}))))'
    for i, (k, d) in enumerate(target):
        yield f'(declare-const {k} Int)'
        previous = target[i-1][0] if i else '1'
        yield f'(assert (< {previous} {k} {d}))'
        if i:
            yield f'(assert (< {target[i-1][1]} {d}))'
            yield f'(assert {hit(rows[i], rows[n+i-1], k)})'
    yield '(assert (>= d1 (+ d0 2)))'
    for row, later in permutations(rows, 2):
        yield f'(assert {safe(row, later, target)})'


def moves(n):
    rows, target = instance(n)
    # Keep the last pair. For every other suffix row, discard its partner
    # and try each remaining job in both equality cases.
    for i in range(1, n-1):
        k, d = target[i]
        kept = [r for j, r in enumerate(rows) if j not in (i, n+i-1)]
        for later in kept:
            if later in rows[:i]:
                continue
            _, b, v = later
            x = f'(- (+ {b} {k}) 2)'
            u = f'(- (+ {v} {k}) 2)'
            for candidate in [(d, x, f'(- {d} {x})'), (d, f'(- {d} {u})', u)]:
                terms = [f'(> {candidate[1]} 0)', f'(> {candidate[2]} 0)',
                         hit(candidate, later, k)]
                for other in kept:
                    terms.append(safe(candidate, other, target))
                    terms.append(safe(other, candidate, target))
                yield i, both(terms)


def query(n, active):
    yield from premise(n)
    for i, move in moves(n):
        if i in active:
            yield f'(assert (not {move}))'
    yield '(check-sat)'


if __name__ == '__main__':
    import argparse
    from verification.four_smt import solve

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit', action='store_true', help='write the main SMT-LIB query')
    args = parser.parse_args()
    active = {1, 2, 3}
    if args.emit:
        print(*query(5, active), sep='\n')
    else:
        # Leaving out any one early row permits a blocked instance.
        for i in sorted(active):
            solve(query(5, active-{i}), ['sat'])
        solve(query(5, active), ['unsat'])
        print('Five entries admit an exchange. All three row omission controls passed.')
