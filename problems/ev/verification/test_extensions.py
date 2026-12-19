"""Direct integer schedules and supply games, with no virtual rows in the oracle."""
from collections import defaultdict
from itertools import product
import unittest

from preview import Dispatcher, dispatch_rates, rate_requirements
from verification.calendars import attainable, calendars


def physical_plans(jobs):
    horizon = max(jobs)[0]
    choices = []
    for d, energy, cap in jobs:
        choices.append([row + (0,)*(horizon-d) for row in product(range(cap+1), repeat=d)
                        if sum(row) == energy])
    exact = defaultdict(set)
    for rows in product(*choices):
        columns = tuple(zip(*rows))
        exact[tuple(map(sum, columns))].add(columns)
    # Enumerate upper bounds directly, retaining all compatible schedules.
    limits = defaultdict(set)
    ceiling = sum(c for _, _, c in jobs)
    for profile, schedules in exact.items():
        for supply in product(*(range(p, ceiling+1) for p in profile)):
            limits[supply].update(schedules)
    return exact, limits


def cases():
    for d, h in product(range(1, 5), repeat=2):
        for a, b in product(range(1, d+1), range(1, 2*h+1)):
            yield ((d, a, 1), (h, b, 2))
    yield ((2, 1, 1), (4, 3, 2), (3, 1, 1))
    yield ((2, 3, 2), (4, 5, 2))
    yield ((3, 3, 2), (5, 2, 1))


class TestExtensions(unittest.TestCase):
    def test_physical_games(self):
        fleets = games = exact_count = limit_count = saved = 0
        for jobs in cases():
            fleets += 1
            horizon = max(jobs)[0]
            events = rate_requirements(jobs)
            least = tuple(max([t] + [d for k, d in events if k <= t])
                          for t in range(1, horizon+1))
            exact, limits = physical_plans(jobs)
            exact_count += len(exact)
            limit_count += len(limits)
            for curtail, actions in ((False, exact), (True, limits)):
                for f in calendars(horizon):
                    expected = all(last >= need for last, need in zip(f, least))
                    self.assertEqual(attainable(actions, f), expected, (jobs, curtail, f))
                    games += 1
                worst = [0]*horizon
                for supply, schedules in actions.items():
                    for adaptive in (False, True):
                        # Count what the dispatcher actually reads before each yield.
                        read = []

                        def stream():
                            for p in supply:
                                read.append(p)
                                yield p

                        history = []
                        for i, (end, power) in enumerate(dispatch_rates(
                                jobs, stream(), curtail=curtail, adaptive=adaptive)):
                            self.assertEqual(end, len(read))
                            self.assertGreaterEqual(end, i+1)
                            if adaptive:
                                worst[i] = max(worst[i], end)
                                self.assertLessEqual(end, least[i])
                                saved += end < least[i]
                            else:
                                self.assertEqual(end, least[i])
                            history.append(power)
                        self.assertIn(tuple(history), schedules, (jobs, supply))
                self.assertEqual(tuple(worst), least, (jobs, curtail))
        print('Integer rates:', fleets, 'fleets,', games, 'calendar games,',
              exact_count, 'exact profiles,', limit_count, 'capacity profiles,',
              saved, 'decisions with shorter prefixes')

    def test_rate_boundaries(self):
        self.assertEqual(rate_requirements([(2, 1, 1), (4, 3, 2)]), ((1, 2),))
        self.assertEqual(rate_requirements([(2, 1, 1), (4, 2, 2)]), ())
        c = 10**40
        self.assertEqual(rate_requirements([(2, 1, 1), (4, c+1, c)]), ((1, 2),))
        self.assertEqual(list(dispatch_rates([(2, 1, c)], [c, 0], curtail=True)),
                         [(1, (1,)), (2, (0,))])
        for jobs in ([], [(2, 5, 2)], [(3, 1, 0)], [(1, True, 1)], [(1, 1, 1.0)]):
            with self.assertRaises(ValueError):
                rate_requirements(jobs)

    def test_residual_query(self):
        # The current load is 1 in all three second slots. The residual
        # state after the first slot decides whether to ask for slot 3.
        jobs = ((3, 1, 1), (5, 3, 1))
        exact, _ = physical_plans(jobs)
        self.assertEqual(rate_requirements(jobs), ((2, 3),))
        easy = (0, 1, 1, 1, 1)
        hard = ((1, 1, 0, 1, 1), (1, 1, 2, 0, 0))
        for p in (easy, *hard):
            actions = list(dispatch_rates(jobs, p, adaptive=True))
            self.assertIn(tuple(x for _, x in actions), exact[p])
            self.assertEqual(actions[1][0], 2 if p == easy else 3)
            self.assertEqual(actions[0][1], (0, p[0]))
            self.assertEqual(actions[1][1], (1, 0) if p == hard[0] else (0, 1))
        for p, required in zip(hard, (1, 0)):
            self.assertEqual({sum(col[0] for col in h[:2]) for h in exact[p]}, {required})
        self.assertTrue({h[:1] for h in exact[hard[0]]} & {h[:1] for h in exact[hard[1]]})
        self.assertFalse({h[:2] for h in exact[hard[0]]} & {h[:2] for h in exact[hard[1]]})

    def test_supply_and_timing(self):
        jobs = [(2, 1, 1), (4, 3, 2)]
        for profile, first in [([0, 3, 0, 1], 1), ([1, 3, 0, 0], 2),
                               ([1, 0, 2, 1], 2)]:
            self.assertEqual(next(dispatch_rates(jobs, profile, adaptive=True))[0], first)
        for profile in ([1], [1, -1], [1, 1.5], [4, 0, 0, 0]):
            with self.assertRaises(ValueError):
                list(dispatch_rates(jobs, profile, adaptive=True))
        user = Dispatcher([(2, 1), (4, 2)], flexible=True, curtail=True)
        self.assertEqual(user.step([1, 100]), (0, 1))
        with self.assertRaises(ValueError):
            user.step([99])
        self.assertEqual(user.step([100]), (1, 1))
        self.assertEqual(user.step([20]), (0, 0))
