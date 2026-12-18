"""Fixed finite tests. Run with python3 -B -m unittest verification.test_preview."""
from itertools import combinations, product
import unittest

from preview import Dispatcher, minimum_preview, obstruction
from verification.check import commands, lower_bound
from verification.game import fleets, possible


def profiles(jobs):
    """Offline feasibility by row subsets. Independent of the game recursion."""
    options = [combinations(range(d), a) for d, a in jobs]
    totals = set()
    for schedule in product(*options):
        p = [0]*max(d for d, _ in jobs)
        for slots in schedule:
            for i in slots:
                p[i] += 1
        totals.add(tuple(p))
    return totals


class TestPreview(unittest.TestCase):
    def dispatch(self, jobs, p):
        user = Dispatcher(jobs)
        rows = [[] for _ in jobs]
        for i in range(len(p)):
            bits = user.step(p[i:i+1+user.lead])
            self.assertEqual(len(bits), len(jobs))
            for row, x in zip(rows, bits):
                self.assertIn(x, (0, 1))
                if x:
                    row.append(i+1)
        self.assertEqual(commands(jobs, rows), p)
        return tuple(map(tuple, rows))

    def test_game_and_witness(self):
        count = positive = 0
        for n, end in ((2, 8), (3, 6), (4, 5)):
            for jobs in fleets(n, end):
                count += 1
                lead = minimum_preview(jobs)
                self.assertTrue(possible(jobs, lead), jobs)
                proof = obstruction(jobs)
                if lead:
                    self.assertFalse(possible(jobs, lead-1), jobs)
                    self.assertEqual(lower_bound(jobs, proof), lead, jobs)
                    for _, plan in proof:
                        self.dispatch(jobs, commands(jobs, plan))
                    positive += 1
                else:
                    self.assertIsNone(proof)
        self.assertEqual(count, 5497)
        print(f"Game checked {count} fleets, {positive} positive bounds")

    def test_all_profiles(self):
        count = instances = 0
        for n, end in ((1, 6), (2, 6), (3, 5), (4, 4)):
            for jobs in fleets(n, end):
                instances += 1
                for p in profiles(jobs):
                    self.dispatch(jobs, p)
                    count += 1
        print(f"Policy checked {count} fleet/profile pairs over {instances} fleets")

    def test_named_cases(self):
        # Mo et al., extended manuscript, Proposition 11. Late car first.
        jobs = [(6, 4), (3, 2)]
        self.assertEqual(minimum_preview(jobs), 2)
        self.assertEqual(self.dispatch(jobs, (1, 2, 0, 1, 1, 1)),
                         ((2, 4, 5, 6), (1, 2)))
        self.assertEqual(self.dispatch(jobs, (1, 2, 2, 1, 0, 0)),
                         ((1, 2, 3, 4), (2, 3)))
        self.assertEqual(minimum_preview([(2, 1), (4, 2)]), 1)
        # An early full car outranks a late car with larger residual demand.
        self.assertEqual(Dispatcher([(5, 4), (2, 2)]).step([1]), (0, 1))
        self.assertEqual(Dispatcher([(5, 1), (2, 1)]).step([1]), (0, 1))
        self.assertEqual(minimum_preview([(6, 2), (6, 6), (6, 1)]), 0)
        self.assertEqual(minimum_preview([(8, 5), (9, 6)]), 0)

    def test_far_from_first_slot(self):
        for jobs in ([(7, 5), (11, 2)], [(7, 2), (11, 9)]):
            self.assertEqual(minimum_preview(jobs), 2)
            self.assertEqual(lower_bound(jobs, obstruction(jobs)), 2)
        # Other deadlines before, between and after the selected pair.
        jobs = [(11, 11), (4, 4), (8, 1), (1, 1), (10, 4), (7, 3)]
        self.assertEqual(minimum_preview(jobs), 6)
        self.assertEqual(lower_bound(jobs, obstruction(jobs)), 6)
        for _, plan in obstruction(jobs):
            self.dispatch(jobs, commands(jobs, plan))

    def test_reject_broken_witnesses(self):
        jobs = [(2, 1), (4, 2)]
        one, two = obstruction(jobs)
        for witness in ((one, one), (({4}, one[1]), two),
                        ((one[0], [{3}, {1, 2}]), two),
                        ((one[0], [{2}, [1, 1]]), two),
                        ((set(), one[1]), (set(), two[1]))):
            with self.assertRaises(ValueError):
                lower_bound(jobs, witness)

    def test_bad_inputs(self):
        for jobs in ([], [(1, 2)], [(0, 0)], [(1, 0)], [(True, 1)], [(4, 2.5)]):
            with self.assertRaises(ValueError):
                minimum_preview(jobs)
        user = Dispatcher([(2, 1), (4, 2)])
        for invalid in ([1], [1, 2, 0], [3, 2], [True, 1], [0, 0]):
            with self.assertRaises(ValueError):
                user.step(invalid)
        user.step([1, 2])
        with self.assertRaises(ValueError):
            user.step([1, 0])
        for window in ([2, 0], [0, 0], [0]):
            user.step(window)
        with self.assertRaises(ValueError):
            user.step([])


if __name__ == "__main__":
    unittest.main()
