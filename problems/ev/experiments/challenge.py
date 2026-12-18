"""Explore larger finite games and test a tempting shortcut. Outside replay.

From problems/ev run python3 -B -m experiments.challenge.
"""
from itertools import combinations, product

from preview import minimum_preview, obstruction
from verification.check import lower_bound
from verification.game import fleets, moves, possible, reveal, win


def first_actions(jobs, p):
    options = [combinations(range(d), a) for d, a in jobs]
    for schedule in product(*options):
        if all(sum(t in row for row in schedule) == amount
               for t, amount in enumerate(p)):
            yield tuple(int(0 in row) for row in schedule)


def mask():
    # Add an identical third-car schedule to two incompatible pair commands.
    jobs = [(2, 1), (4, 2), (4, 1)]
    for t in range(4):
        one, two = (tuple(v + int(i == t) for i, v in enumerate(p))
                    for p in [(1, 2, 0, 0), (1, 0, 1, 1)])
        shared = set(first_actions(jobs, one)) & set(first_actions(jobs, two))
        if shared:
            print("First masked conflict", t+1, one, two, sorted(shared))
            return


def challenge(n, horizon):
    total = 0
    for jobs in fleets(n, horizon):
        # Check only horizons beyond the verification suite.
        if jobs[-1][0] <= {3: 6, 4: 5}[n]:
            continue
        prediction = minimum_preview(jobs)
        if not possible(jobs, prediction) or (
                prediction and possible(jobs, prediction-1)):
            raise ArithmeticError(("game disagrees", jobs, prediction))
        if prediction and lower_bound(jobs, obstruction(jobs)) != prediction:
            raise ArithmeticError(("witness disagrees", jobs, prediction))
        total += 1
        if win.cache_info().currsize > 200000:
            win.cache_clear()
            reveal.cache_clear()
            moves.cache_clear()
    print("Additional games", n, horizon, total)


if __name__ == "__main__":
    mask()
    challenge(3, 8)
    challenge(4, 6)
