"""Fixed checks for the closed inverse cases. No experimental search imports."""
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
import unittest

from inverse import compress, minimum_fleet, prepend_demand
from preview import requirements
from verification.test_notice import pairs
from verification.five import EARLY, INSERTIONS, PARTNERS, TARGET, scaled, suffixes
from verification.four_smt import family, eliminate


class TestInverse(unittest.TestCase):
    def test_five_forced_demands(self):
        stages = list(suffixes())
        self.assertEqual(list(map(len, stages)), [10, 88, 61, 2, 1])
        self.assertEqual(stages[-1], [EARLY])

    def test_scaled_family(self):
        for s in (11, 12, 13, 21, 70, 200):
            targets = scaled(s)
            extra = tuple((k, k+s+2) for k in range(6, s-5))
            expected = targets[:2] + extra + targets[2:]
            jobs = [(d, 1 if k <= 5 or k == s+1 else d-1) for k, d in expected]
            jobs.extend([(2*s+1, s), (2*s+2, s+3), (2*s+2, s+2)])
            self.assertEqual(len(expected), s-6)
            self.assertEqual(requirements(jobs), expected)
            self.assertEqual(requirements(jobs + [(3*s, 3*s)]), expected)
            if s == 11:
                self.assertEqual(tuple(jobs), EARLY + PARTNERS)
                self.assertEqual(expected, TARGET)

    def test_variable_decisions(self):
        for s in range(11, 19):
            for a, c, f in combinations(range(3, s-4), 3):
                if c < a+2:
                    continue
                base = ((a, s+a), (c, s+c), (f, s+f+2), (s-3, 2*s-1), (s+1, 2*s))
                full = tuple((k, s+k+(2 if k > c else 0)) for k in range(1, s-2))
                for expected in (base, full + base[-1:]):
                    rows = [(d, 1 if k <= c or k == s+1 else d-1) for k, d in expected]
                    jobs = rows + [(2*s+1, s), (2*s+2, s+3), (2*s+2, s+2)]
                    self.assertEqual(requirements(jobs), expected)

    def test_five_car_counts(self):
        # With q+1 jobs there is exactly one row at each listed deadline
        # and one interior terminal job. Earlier rows cannot change the
        # minimum pair index at any later deadline.
        target = TARGET[1:]

        def count(i, later):
            if i < 0:
                self.assertEqual(requirements(later), target)
                return 1
            k, d = target[i]
            total = 0
            for x in range(1, d):
                jobs = ((d, x),) + later
                indices = [t for t, h, _, _ in pairs(jobs) if h == d]
                if indices and min(indices) == k:
                    total += count(i-1, jobs)
            return total

        for horizon, expected in ((24, 0), (25, 2), (26, 0)):
            self.assertEqual(sum(count(3, ((horizon, b),))
                                 for b in range(2, horizon-1)), expected)

    def test_decreasing_minimum(self):
        for s in (11, 12, 19, 50):
            for prefix in ((5,), (4, 5)):
                targets = tuple((k, s+k) for k in prefix)
                targets += tuple((k, s+k+2) for k in range(6, s-4))
                targets += ((s-3, 2*s-1), (s+1, 2*s))
                early = [(d, 2 if k <= 5 else d-1) for k, d in targets[:-1]]
                early.append((2*s, 1))
                separate = [(2*s+2, s+3), (2*s+2, s+2)]
                shared = [(2*s+3, s+3)]
                for extra in (separate, shared, shared + [(2*s+4, 2*s+4)]):
                    self.assertEqual(requirements(early + extra), targets)

    def test_five_to_eight(self):
        for count in range(4):
            for extra in combinations(INSERTIONS, count):
                expected = tuple(sorted(TARGET + tuple(r for r, _ in extra)))
                base = EARLY + PARTNERS + tuple(x for _, x in extra)
                for horizon in (24, 25, 45):
                    jobs = base if horizon == 24 else base + ((horizon, horizon),)
                    self.assertEqual(max(jobs)[0], horizon)
                    self.assertEqual(len(jobs), len(expected)+3+(horizon > 24))
                    self.assertEqual(requirements(jobs), expected)
                    raw = {(k, d) for k, d, _, _ in pairs(jobs)}
                    self.assertTrue(set(expected) <= raw)
                    for t, h in raw:
                        self.assertTrue(any(k <= t and d >= h for k, d in expected))

    def test_reconstruct_four(self):
        # Evaluate the symbolic construction at its seed without an SMT solver.
        fleets = json.loads(Path(__file__).with_name('four_fleets.json').read_text())
        for jobs in fleets:
            events = requirements(jobs)
            inputs = tuple(k for k, _ in events) + tuple(d for _, d in events) + (1,)

            def value(form):
                return sum(a*b for a, b in zip(form, inputs, strict=True))

            times, edges, limits = family(jobs)
            constraints, stack = eliminate(edges, limits)
            self.assertTrue(all(value(row) >= 0 for row in constraints))
            demand = {-1: 0}
            for i, bounds in reversed(stack):
                demand[i] = min(demand[j]+value(w) for j, w in bounds)
            for i, j, w in edges:
                self.assertLessEqual(demand[j]-demand[i], value(w))
            rebuilt = [(value(d), demand[i]) for i, d in enumerate(times)]
            self.assertEqual(max(rebuilt)[0], max(jobs)[0])
            self.assertEqual(requirements(rebuilt), events)

    def test_four_seeds(self):
        # Check the concrete schedules independently of the symbolic lift.
        fleets = json.loads(Path(__file__).with_name('four_fleets.json').read_text())
        self.assertTrue(fleets)
        for jobs in fleets:
            raw = {(k, d) for k, d, _, _ in pairs(jobs)}
            retained = sorted((k, d) for k, d in raw if not any(
                t <= k and h >= d and (t, h) != (k, d) for t, h in raw))
            self.assertEqual(len(retained), 4)
            self.assertEqual(tuple(retained), requirements(jobs))
            self.assertLessEqual(len(jobs), 6)
            self.assertEqual(max(h for h, _ in jobs), retained[-1][1]+2)
        self.check(((3, 5), (4, 6), (6, 8), (8, 9)), 11, 6)

    def test_prepend(self):
        total = 0
        for d in range(2, 8):
            types = [(h, b) for h in range(d+1, 11) for b in range(1, h+1)]
            for later in combinations_with_replacement(types, 2):
                possible = {}
                for a in range(1, d):
                    raw = [k for k, h, _, _ in pairs(((d, a),)+later) if h == d]
                    if raw:
                        possible.setdefault(min(raw), set()).add(a)
                for k in range(1, d):
                    self.assertIn(prepend_demand((k, d), later), possible.get(k, {None}))
                    total += 1
        print(f"Checked {total} first-demand queries against all early demands")
        self.assertIsNone(prepend_demand((2, 3), ()))
        self.assertIsNone(prepend_demand((3, 5), ((7, 2), (8, 1), (11, 9))))
        with self.assertRaises(ValueError):
            prepend_demand((2, 3), ((3, 2),))
        d = 10**40
        self.assertEqual(prepend_demand((d-1, d), ((d+2, 2),)), d-1)

    def test_exchange_controls(self):
        # The first five rows are early witnesses. The last four are
        # partners of rows 1 through 4 in order. See exchange.md for origin.
        controls = (
            ((11, 8), (13, 1), (15, 1), (17, 8), (18, 1),
             (16, 5), (17, 7), (19, 16), (20, 18)),
            ((22, 5), (24, 1), (26, 25), (27, 1), (28, 27),
             (26, 5), (29, 22), (30, 14), (30, 15)),
            ((11, 3), (13, 3), (14, 3), (17, 10), (18, 11),
             (15, 2), (17, 9), (19, 16), (20, 18)),
        )
        for needed, jobs in enumerate(controls, 1):
            target = requirements(jobs)
            self.assertEqual(len(target), 5)
            for i in range(1, 5):
                witnesses = [j for k, d, a, j in pairs(jobs) if a == i and (k, d) == target[i]]
                self.assertEqual(witnesses, [i+4])
            # Enumerate all replacement demands, keeping the first demand
            # fixed but allowing its index to rise, as in the lemma.
            successful = set()
            for i in (1, 2, 3):
                kept = tuple(r for j, r in enumerate(jobs) if j not in (i, i+4))
                for x in range(1, jobs[i][0]):
                    trial = kept + ((jobs[i][0], x),)
                    raw = {(k, d) for k, d, _, _ in pairs(trial)}
                    if set(target[1:]) <= raw and all(
                            any(k <= t and d >= h for k, d in target) for t, h in raw):
                        successful.add(i)
            self.assertEqual(successful, {needed})
            for horizon in (max(jobs)[0], 10**40):
                source = jobs if horizon == max(jobs)[0] else jobs + ((horizon, horizon),)
                for fleet in (source, source[::-1], source + source):
                    result = compress(fleet)
                    self.assertEqual(requirements(result), target)
                    self.assertEqual(max(result)[0], horizon)
                    self.assertLessEqual(len(result), 8 + (horizon > target[-1][1]+2))

    def test_five_prefix(self):
        # Both slot one and adjacency allow two successive adjustments.
        for d, k in ((7, 1), (15, 4)):
            jobs = ((d, 1),) + EARLY[1:] + PARTNERS
            x = prepend_demand((k, d), jobs[1:])
            self.assertIsNotNone(x)
            fleet = ((d, x),) + jobs[1:] + ((25, 25),)
            self.assertEqual(requirements(fleet), ((k, d),) + TARGET[1:])
            reduced = compress(fleet + fleet)
            self.assertEqual(requirements(reduced), requirements(fleet))
            self.assertLessEqual(len(reduced), 9)

    def test_compression(self):
        cases = [
            ((3, 1), (4, 1), (5, 1), (6, 3), (7, 5)),
            ((5, 1), (7, 1), (8, 1), (9, 6), (10, 8), (11, 11)),
            ((5, 1), (6, 1), (8, 1), (9, 1), (10, 6), (11, 9), (12, 12)),
            ((5, 3), (7, 3), (8, 3), (9, 2), (10, 8), (10**40, 1)),
        ]
        for jobs, size in zip(cases, (4, 6, 7, 6)):
            reduced = compress(jobs[::-1]+jobs)
            self.assertEqual(len(reduced), size)
            self.assertEqual(requirements(reduced), requirements(jobs))
            self.assertEqual(max(reduced)[0], max(jobs)[0])
        for subset in combinations(cases[0], 4):
            self.assertNotEqual(requirements(subset), requirements(cases[0]))
        self.assertEqual(compress(cases[0]), ((3, 2), (4, 2), (5, 1), (7, 5)))
        self.check(((3, 5), (4, 6), (6, 8), (8, 9)), 12, 7)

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

    def test_boundary(self):
        # A separated interior row can increase the second lead.
        self.check(((2, 4), (3, 6), (6, 7)), 10, 4)
        self.check(((2, 4), (3, 6), (5, 7)), 10, None)
        # Opposite orientations can realize a final drop with no extra row.
        self.check(((2, 4), (4, 6), (5, 7), (7, 8)), 12, 5)
        # Three lead-two rows cannot all fit in two consecutive slots.
        self.check(((2, 4), (4, 6), (5, 7), (6, 8), (8, 9)), 12, 8)
        # A listed d+1 can rule out the mixed construction.
        self.check(((3, 6), (5, 7), (7, 9), (9, 10)), 13, 7)
        self.check(((3, 6), (5, 7), (6, 8), (8, 9)), 12, 5)
        self.check(((1, 2), (2, 4), (3, 6), (6, 7)), 10**40, 5)

    def test_domain(self):
        self.check((), 1, 1)
        self.check(((1, 3),), 5, 2)
        self.check(((1, 2), (2, 3), (3, 5)), 7, None)
        with self.assertRaises(NotImplementedError):
            minimum_fleet(((2, 5), (3, 7), (5, 8)), 10)
        for events in [((True, 2),), ((1, 3), (1, 4)), ((2, 4), (3, 4)),
                       ((0, 2),), ((3, 3),), ((1, 7),)]:
            with self.assertRaises(ValueError):
                minimum_fleet(events, 8)
        with self.assertRaises(ValueError):
            minimum_fleet((), 0)
