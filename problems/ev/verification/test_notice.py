"""Adversarial checks for the minimum disclosure schedule and the fast sweep."""
from itertools import combinations
import unittest

from preview import Dispatcher, _witness, minimum_preview, obstruction, requirements
from verification.calendars import attainable, calendars, plans
from verification.common_prefix import common_prefix_allocation
from verification.check import commands, conflict
from verification.game import fleets


def pairs(jobs):
    """Direct calculation in the coordinates of the original conjecture."""
    for i, j in combinations(range(len(jobs)), 2):
        if jobs[i][0] > jobs[j][0]:
            i, j = j, i
        d, a = jobs[i]
        end, b = jobs[j]
        r, delta = end-d, b-a
        if r < 2 or a == d or b < 2 or b >= end-1:
            continue
        k = 1 + max(0, 1-delta, delta-r+1)
        if k < d:
            yield k, d, i, j


def expand(events, horizon):
    return tuple(max([t] + [d for k, d in events if k <= t])
                 for t in range(1, horizon+1))


class TestNotice(unittest.TestCase):
    def test_labeled_games(self):
        games = winning = traces = 0
        for n, cap in ((2, 5), (3, 5), (4, 4)):
            for jobs in fleets(n, cap):
                horizon = jobs[-1][0]
                events = requirements(jobs)
                least = expand(events, horizon)
                actions = plans(jobs)
                extreme = {
                    (k, d): tuple(d-1 if t <= k else horizon
                                  for t in range(1, horizon+1))
                    for k, d in events
                }
                for f in extreme.values():
                    self.assertTrue(all(t <= end for t, end in enumerate(f, 1)))
                    self.assertTrue(all(a <= b for a, b in zip(f, f[1:])))
                    self.assertFalse(attainable(actions, f), (jobs, f))
                for f in calendars(horizon):
                    ok = attainable(actions, f)
                    predicted = all(f[k-1] >= d for k, d in events)
                    self.assertEqual(ok, predicted, (jobs, f))
                    for k, d in events:
                        if f[k-1] < d:
                            self.assertTrue(all(
                                end <= maximal
                                for end, maximal in zip(f, extreme[k, d])
                            ), (jobs, f, (k, d)))
                    # In a block calendar every announcement lasts to its end.
                    if all(f[end-1] == end for end in f):
                        boundaries = {s for s in range(1, horizon) if f[s-1] == s}
                        safe = all(not boundaries.intersection(range(k, d))
                                   for k, d in events)
                        self.assertEqual(ok, safe, (jobs, f))
                    games += 1
                    winning += ok
                for profile, schedules in actions.items():
                    policy = Dispatcher(jobs, flexible=True)
                    history = []
                    for t, end in enumerate(least):
                        self.assertEqual(policy.window_size, end-t)
                        bits = policy.step(profile[t:end])
                        history.append(sum(x << i for i, x in enumerate(bits)))
                    self.assertIn(tuple(history), schedules)
                    self.assertEqual(policy.window_size, 0)
                    traces += 1
        print(f"Calendars checked {games} games, {winning} winning, {traces} policy runs")

    def test_review_boundaries(self):
        # The hidden block in profile 1 must prioritize slot 3 over padding 2.
        jobs = ((2, 1), (5, 3), (3, 1))
        witness = _witness(jobs, (1, 2, 0, 1))
        self.assertEqual(set(witness[1][1][2]), {3})
        self.assertEqual(conflict(jobs, witness), (1, 2))
        # Different first observations need not share a first allocation.
        actions = plans(((2, 1), (2, 1)))
        self.assertTrue(attainable(actions, (1, 2)))
        self.assertFalse({s[0] for s in actions[(0, 2)]} &
                         {s[0] for s in actions[(2, 0)]})

    def test_paper_example(self):
        # All three pairs of profiles are feasible. Only the middle pair
        # admits the same first action, charging both original cars.
        pair = ((2, 1), (4, 2))
        fleet = pair + ((4, 1),)
        cases = (
            (pair, (1, 2, 0, 0), (1, 0, 1, 1), set()),
            (fleet, (2, 2, 0, 0), (2, 0, 1, 1), {3}),
            (fleet, (1, 3, 0, 0), (1, 0, 2, 1), set()),
        )
        for jobs, first, second, expected in cases:
            actions = plans(jobs)
            left = {history[0] for history in actions[first]}
            right = {history[0] for history in actions[second]}
            self.assertEqual(left & right, expected)
            self.assertEqual(requirements(jobs), ((1, 2),))

    def test_common_labeled_prefix(self):
        jobs = [(6, 4), (3, 2)]
        first = (1, 2, 0, 1, 1, 1)
        second = (1, 2, 2, 1, 0, 0)
        self.assertIsNotNone(common_prefix_allocation(jobs, first, first, 1))
        self.assertIsNotNone(common_prefix_allocation(jobs, second, second, 1))
        self.assertIsNone(common_prefix_allocation(jobs, first, second, 1))

        jobs = [(2, 1), (4, 2), (4, 1)]
        witness = obstruction(jobs)
        profiles_for_witness = [commands(jobs, plan) for _, plan in witness]
        self.assertIsNone(common_prefix_allocation(
            jobs, *profiles_for_witness, 1
        ))

        jobs = [(2, 1), (3, 1), (5, 3)]
        witness = obstruction(jobs, by=2)
        profiles_for_witness = [commands(jobs, plan) for _, plan in witness]
        self.assertIsNotNone(common_prefix_allocation(
            jobs, *profiles_for_witness, 1
        ))
        self.assertIsNone(common_prefix_allocation(
            jobs, *profiles_for_witness, 2
        ))

    def test_overlapping_irregular_notice(self):
        jobs = [(2, 1), (3, 1), (5, 3)]
        events = requirements(jobs)
        self.assertEqual(events, ((1, 2), (2, 3)))
        calendar = (3, 3, 4, 5, 5)
        actions = plans(jobs)
        for profile in actions:
            dispatcher = Dispatcher(jobs, flexible=True)
            history = []
            for t, end in enumerate(calendar):
                bits = dispatcher.step(profile[t:end])
                history.append(sum(x << i for i, x in enumerate(bits)))
            self.assertIn(tuple(history), actions[profile])

    def test_all_filler_types(self):
        # Pin the target pair even when another pair imposes a larger bound.
        # Every other job type is present together, including duplicate targets.
        extra = tuple((d, a) for d in range(1, 12) for a in range(1, d+1))
        count = 0
        for pair in fleets(2, 10):
            for event in pairs(pair):
                jobs = pair + extra
                witness = _witness(jobs, event)
                k, d = event[:2]
                self.assertEqual(conflict(jobs, witness), (k, d))
                (_, zero), (_, one) = witness
                for x, y in zip(zero[:2], one[:2]):
                    self.assertEqual({t for t in x if t < k}, {t for t in y if t < k})
                for x, y in zip(zero[2:], one[2:]):
                    self.assertEqual({t for t in x if t < d}, {t for t in y if t < d})
                count += 1
        print(f"Checked {count} target pairs with {len(extra)} additional jobs each")

    def test_sweep(self):
        count = 0
        for n, cap in ((3, 8), (4, 6)):
            for ordered in fleets(n, cap):
                jobs = ordered[::-1]
                horizon = jobs[0][0]
                events = requirements(jobs)
                slow = tuple((k, d) for k, d, _, _ in pairs(jobs))
                self.assertEqual(expand(events, horizon), expand(slow, horizon), jobs)
                if all(a < d for d, a in jobs):
                    self.assertEqual(events, requirements((d, d-a) for d, a in jobs))
                for k, d in events:
                    self.assertEqual(conflict(jobs, obstruction(jobs, by=k)), (k, d))
                for (k, d), (later, end) in zip(events, events[1:]):
                    self.assertTrue(k < later and d < end)
                count += 1
        print(f"Checked fast sweep against all pairs on {count} fleets")

    def test_timing_and_irrevocability(self):
        # Touching requirements merge under block disclosure.
        touching = [(2, 1), (3, 1), (5, 3)]
        self.assertEqual(requirements(touching), ((1, 2), (2, 3)))
        actions = plans(touching)
        self.assertTrue(attainable(actions, (2, 3, 3, 4, 5)))
        self.assertTrue(attainable(actions, (3, 3, 3, 4, 5)))
        self.assertFalse(attainable(actions, (2, 2, 3, 4, 5)))
        jobs = [(2, 1), (6, 1), (8, 4)]
        self.assertEqual(requirements(jobs), ((1, 2), (3, 6)))
        self.assertEqual(minimum_preview(jobs), 3)
        self.assertEqual(conflict(jobs, obstruction(jobs, by=4)), (3, 6))
        self.assertIsNone(obstruction(jobs, by=2))
        for bad in (0, True, 9):
            with self.assertRaises(ValueError):
                obstruction(jobs, by=bad)
        actions = plans(jobs)
        self.assertTrue(attainable(actions, (2, 2, 6, 6, 6, 6, 7, 8)))
        self.assertFalse(attainable(actions, (1, 2, 6, 6, 6, 6, 7, 8)))
        self.assertFalse(attainable(actions, (2, 2, 5, 6, 6, 6, 7, 8)))
        for profile, schedules in actions.items():
            policy = Dispatcher(jobs, flexible=True)
            history = []
            for t, end in enumerate((2, 2, 6, 7, 7, 7, 7, 8)):
                if t in (0, 2, 4):
                    with self.assertRaises(ValueError):
                        policy.step(profile[t:end-1])
                bits = policy.step(profile[t:end])
                history.append(sum(x << i for i, x in enumerate(bits)))
            self.assertIn(tuple(history), schedules)
        policy = Dispatcher(jobs, flexible=True)
        with self.assertRaises(ValueError):
            policy.step([0]*9)
        policy.step([1, 0, 1])
        with self.assertRaises(ValueError):
            policy.step([1, 1])

    def test_encoded_horizon(self):
        h = 10**40
        self.assertEqual(requirements([(h, h-1), (h+2, h)]), ((1, h),))
        self.assertEqual(requirements([(h, 1), (h+2, h)]), ((h-1, h),))
        self.assertEqual(requirements([(h, h), (h+2, h)]), ())
