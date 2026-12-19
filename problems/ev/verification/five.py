"""Fixed finite lemma for five.md. Only early rows and necessary pair tests."""

TARGET = ((3, 14), (5, 16), (6, 19), (8, 21), (12, 22))
EARLY = ((14, 1), (16, 1), (19, 18), (21, 20), (22, 1))
PARTNERS = ((23, 11), (24, 14), (24, 13))
INSERTIONS = (((1, 12), (12, 1)), ((2, 13), (13, 1)), ((7, 20), (20, 19)))


def index(row, partner):
    d, x = row
    h, b = partner
    return max(1, 2+x-b, 2+d-x-h+b)


def safe(rows, targets, partner):
    h, b = partner
    return b == 1 or b == h-1 or all(
        h < d+2 or index(row, partner) >= k
        for row, (k, d) in zip(rows, targets, strict=True))


def possible(rows, targets):
    # Different entries may use different partners. Ignore interactions
    # between these hypothetical partners and their roles as early jobs.
    for row, (k, d) in zip(rows, targets, strict=True):
        if not any(index(row, (d+2, b)) == k and safe(rows, targets, (d+2, b))
                   for b in range(2, d+1)):
            return False
    return True


def suffixes():
    states = [()]
    for i in reversed(range(len(TARGET))):
        d = TARGET[i][1]
        limit = d//2 if i == len(TARGET)-1 else d-1
        states = [((d, x),)+later for later in states for x in range(1, limit+1)
                  if all(safe(((d, x),), TARGET[i:i+1], y) for y in later)
                  and possible(((d, x),)+later, TARGET[i:])]
        yield states


def scaled(s):
    return ((3, s+3), (5, s+5), (s-5, 2*s-3), (s-3, 2*s-1), (s+1, 2*s))


def lemma(*, variable=False, suffix=False):
    # Check arbitrary partner deadlines directly, without shortening.
    targets = scaled_linear()
    yield '(set-logic QF_LIA)'
    for name in ['s'] + [f'{v}{i}' for i in range(5) for v in 'xhb']:
        yield f'(declare-const {name} Int)'
    yield '(assert (>= s 11))'
    if variable:
        for name in 'acf':
            yield f'(declare-const {name} Int)'
        yield '(assert (and (>= a 3) (>= c (+ a 2)) (< c f) (<= f (- s 5))))'
        targets[:3] = [('a', '(+ s a)'), ('c', '(+ s c)'), ('f', '(+ s f 2)')]
    yield '(assert (<= x4 s))'
    active = range(1 if suffix else 0, 5)
    for i in active:
        k, d = targets[i]
        yield f'(assert (< 0 x{i} {d}))'
        yield f'(assert (>= h{i} (+ {d} 2)))'
        yield f'(assert (<= 2 b{i} (- h{i} 2)))'
        for j in active:
            for h, b in [(f'h{j}', f'b{j}'), (targets[j][1], f'x{j}')]:
                demand = f'(+ 2 (- x{i} {b}))'
                idle = f'(+ 2 (- {d} x{i}) (- {b} {h}))'
                eligible = f'(and (>= {h} (+ {d} 2)) (<= 2 {b} (- {h} 2)))'
                yield (f'(assert (=> {eligible} '
                       f'(or (>= {demand} {k}) (>= {idle} {k}))))')
                if j == i and b == f'b{i}':
                    yield f'(assert (and (<= {demand} {k}) (<= {idle} {k})))'
    yield '(check-sat)'
    third = '(- (+ s f 2) 1)' if variable else '(- (* 2 s) 4)'
    first = '(<= x1 2)' if suffix else '(= x0 1) (= x1 1)'
    yield f'(assert (not (and {first} (= x2 {third}) ' \
          '(= x3 (- (* 2 s) 2)) (= x4 1))))'
    yield '(check-sat)'


def scaled_linear():
    return [('3', '(+ s 3)'), ('5', '(+ s 5)'),
            ('(- s 5)', '(- (* 2 s) 3)'), ('(- s 3)', '(- (* 2 s) 1)'),
            ('(+ s 1)', '(* 2 s)')]


if __name__ == '__main__':
    from verification.four_smt import solve
    solve(lemma(), ['sat', 'unsat'])
    print('Five early demands forced for every integer s >= 11')
    solve(lemma(variable=True), ['sat', 'unsat'])
    print('Variable first three decisions checked')
    solve(lemma(variable=True, suffix=True), ['sat', 'unsat'])
    print('Four-row suffix checked without the first row')
