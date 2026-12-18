"""Fixed checks for the closed inverse cases. No experimental search imports."""
from itertools import combinations, product
import unittest

from inverse import minimum_fleet
from preview import requirements
from verification.test_notice import pairs


class TestInverse(unittest.TestCase):
    def check(self, events, horizon, size):
        jobs = minimum_fleet(events, horizon)
        if size is None:
            self.assertIsNone(jobs)
            return
        self.assertEqual(len(jobs), size)
        self.assertEqual(max(d for d, _ in jobs), horizon)
        self.assertEqual(requirements(jobs), events)
        raw = {(k, d) for k, d, _, _ in pairs(jobs)}
        self.assertTrue(set(events) <= raw)
        for t, h in raw:
            self.assertTrue(any(k <= t and d >= h for k, d in events))

    def test_two_requirements(self):
        # With three rows the deadlines must be d, D and T. Both early
        # jobs must be nonfull, and the terminal must be an eligible partner.
        total = possible = 0
        for horizon in range(5, 13):
            for d, end in combinations(range(2, horizon-1), 2):
                observed = set()
                for a, b, c in product(range(1, d), range(1, end), range(2, horizon-1)):
                    jobs = ((d, a), (end, b), (horizon, c))
                    at = {}
                    for k, h, _, _ in pairs(jobs):
                        at[h] = min(k, at.get(h, h))
                    if at[d] < at[end]:
                        observed.add((at[d], at[end]))
                for k in range(1, d):
                    for t in range(k+1, end):
                        feasible = (k, t) in observed
                        self.check(((k, d), (t, end)), horizon, 3 if feasible else None)
                        total += 1
                        possible += feasible
        print(f"Checked {total} two-entry targets, {possible} with three-job witnesses")

    def test_rigid_tail(self):
        for horizon in (10, 11, 10**40):
            size = 5 if horizon == 10 else 6
            events = ((3, 5), (5, 7), (7, 8))
            self.check(events, horizon, size)
            self.check(((1, 2),)+events, horizon, size+1)
        # The d+1 lead may be intermediate. A drop among the later
        # deadlines can occur only at the last one.
        self.check(((5, 9), (7, 10), (9, 11), (10, 12), (12, 13)), 15, 7)
        self.check(((5, 9), (7, 10), (9, 11), (11, 12), (12, 13)), 15, None)
        self.check(((5, 9), (8, 10), (9, 12)), 14, None)
        self.check(((5, 9), (6, 11), (7, 12)), 14, None)
        self.check(((5, 9), (7, 10), (8, 11)), 20, 4)
        self.check(((2, 3), (3, 4), (4, 5)), 7, 4)
        for q in (3, 4, 8, 32):
            middle = tuple((d-2, d) for d in range(7, q+5))
            events = ((3, 5),) + middle + ((q+4, q+5),)
            self.check(events, q+8, q+3)

    def test_domain(self):
        self.check((), 1, 1)
        self.check(((1, 3),), 5, 2)
        self.check(((1, 2), (2, 3), (3, 5)), 7, None)
        with self.assertRaises(NotImplementedError):
            minimum_fleet(((2, 4), (3, 6), (5, 7)), 9)
        for events in [((True, 2),), ((1, 3), (1, 4)), ((2, 4), (3, 4)),
                       ((0, 2),), ((3, 3),), ((1, 7),)]:
            with self.assertRaises(ValueError):
                minimum_fleet(events, 8)
        with self.assertRaises(ValueError):
            minimum_fleet((), 0)
