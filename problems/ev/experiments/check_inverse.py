"""Bounded comparisons for the two inverse methods. Separate from replay."""
from itertools import product
from random import Random

from experiments.inverse_lists import abstract_lists, realize
from experiments.symbolic import _binary, _point, realize as symbolic
from inverse import minimum_fleet
from preview import requirements


def arithmetic():
    # Include systems where neither sign of any variable has unit coefficients.
    rng = Random(7351)
    for i in range(600):
        n = i%3+1
        bound = 5
        rows = []
        for j in range(n):
            unit = tuple(int(h == j) for h in range(n))
            rows.extend((unit+(0,), tuple(-x for x in unit)+(bound,)))
        for _ in range(5):
            rows.append(tuple(rng.randint(-4, 4) for _ in range(n))+(rng.randint(-8, 9),))
        if n == 2 and i%2:
            rows.extend([(2, -3, 3), (-2, 3, 2)])

        def legal(x):
            return all(sum(c*v for c, v in zip(row, x)) >= -row[-1] for row in rows)

        possible = any(legal(x) for x in product(range(bound+1), repeat=n))
        for point in (_point(rows, n, bound), _binary(rows, bound)):
            if possible != (point is not None) or (possible and not legal(point)):
                raise AssertionError((rows, point, possible))
    print("Checked both arithmetic routines on 600 bounded systems")


def compare():
    closed = general = 0
    for horizon in range(4, 12):
        for events in sorted(abstract_lists(horizon, horizon-3)):
            answers = []
            try:
                answers.append(minimum_fleet(events, horizon))
                closed += 1
            except NotImplementedError:
                pass
            if horizon <= 9 and len(events) <= 3:
                answers.append(symbolic(events, horizon))
                general += 1
            if not answers:
                continue
            oracle = realize(events, horizon)
            for jobs in answers:
                if jobs is None:
                    if oracle is not None:
                        raise AssertionError((events, jobs, oracle))
                elif (oracle is None or len(jobs) != oracle[0] or
                      max(d for d, _ in jobs) != horizon or requirements(jobs) != events):
                    raise AssertionError((events, jobs, oracle))
    print(f"Checked {closed} closed cases and {general} symbolic cases against witness search")


def boundary():
    checked = 0
    for horizon in range(7, 14):
        for events in abstract_lists(horizon, horizon-3):
            if len(events) < 3:
                continue
            k, d = events[0]
            if k < 2 or d != 2*k:
                continue
            jobs = minimum_fleet(events, horizon)
            oracle = realize(events, horizon)
            if ((len(jobs) if jobs else None) != (oracle[0] if oracle else None)
                    or (jobs and (requirements(jobs) != events or max(jobs)[0] != horizon))):
                raise AssertionError((horizon, events, jobs, oracle))
            checked += 1
    print(f"Checked {checked} boundary cases against witness search")


if __name__ == "__main__":
    arithmetic()
    compare()
    boundary()
