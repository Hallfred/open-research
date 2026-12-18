"""Check the one-row hit inequalities and positive integer witnesses."""
from fractions import Fraction
import sys


def parse(stream, small=False):
    depth, budget, unit = map(int, next(stream).split())
    if (depth, budget, unit) != ((8, 6, 2**40) if small else (20, 14, 2**40)):
        raise ValueError("unexpected ascent parameters")
    rows = {}
    for line in stream:
        n, *numbers = map(int, line.split())
        word, entries = tuple(numbers[:n]), numbers[n:]
        if (n < 0 or len(word) != n or any(r % 2 == 0 for r in word)
                or sum(abs(r)+1 for r in word) > budget or word in rows
                or len(entries) != 2*(budget+1)):
            raise ValueError("invalid history or row")
        row = list(zip(entries[::2], entries[1::2]))
        if (any(not 0 <= a <= b <= unit for a, b in row)
                or sum(a for a, _ in row) > unit):
            raise ValueError("invalid hit intervals")
        rows[word] = row
    if len(rows) != 3**(budget//2):
        raise ValueError("missing histories")
    for word, row in rows.items():
        other = rows[tuple(-r for r in word)]
        if row != other[:1]+other[:0:-1]:
            raise ArithmeticError("column reflection failed")
    return unit, budget, rows


def transition(word, run, budget):
    if not run:
        return ()
    next_word = []
    for r in (run,)+word:
        budget -= abs(r)+1
        if budget < 0:
            break
        next_word.append(r)
    return tuple(next_word)


def witness(rows, budget, unit, upper):
    runs = (0, *range(1-budget, budget, 2))
    matrix = {word: [(transition(word, r, budget), pair[upper])
                     for r, pair in zip(runs, row, strict=True)]
              for word, row in rows.items()}

    def apply(v):
        return {word: sum(p*v[target] for target, p in row) for word, row in matrix.items()}

    v = dict.fromkeys(matrix, 1)
    for _ in range(11):
        v = apply(v)
    if min(v.values()) <= 0:
        raise ArithmeticError("nonpositive witness")
    z = apply(v)
    extremum = max if upper else min
    return extremum(Fraction(z[k], unit*v[k]) for k in v)


def check(stream):
    unit, budget, rows = parse(stream)
    low, high = (witness(rows, budget, unit, flag) for flag in (False, True))
    if not Fraction(13388496, 10**8) < low <= high < Fraction(13394938, 10**8):
        raise ArithmeticError("rate comparison failed")
    print(f"{len(rows)} histories, both componentwise inequalities verified")
    print("First-hit bounds: 0.13388496 < tau < 0.13394938")


if __name__ == "__main__":
    check(sys.stdin)
