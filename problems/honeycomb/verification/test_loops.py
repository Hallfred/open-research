"""Fast regression tests on the two finite loop transfers."""
from fractions import Fraction as Q
from math import factorial
import unittest

from . import crossover, loop_counts, loop_distance


class Loops(unittest.TestCase):
    def test_short_counts(self):
        rows = loop_counts.distributions(6)
        self.assertEqual(rows[4], (125522208, 97024, 32))
        self.assertEqual(rows[6], (1340655988448, 956282864, 287040, 48))
        with self.assertRaises(ValueError):
            loop_counts.distributions(5)

    def test_uncorrected_trace_is_biased(self):
        # At width four the horizontal exceptions cannot simply be ignored.
        self.assertEqual(len(crossover._STATES), 201)
        for z, expected, exact in [(0, 123494053, 125522208),
                                   (1, 123554589, 125619264)]:
            def column(bit):
                return [[(j, c*z**n) for j, n, c in row]
                        for row in crossover._edges(bit)]
            even, odd = column(0), column(1)
            pair = {}
            for i, row in enumerate(even):
                for j, a in row:
                    for k, b in odd[j]:
                        pair[i, k] = pair.get((i, k), 0) + a*b
            total = sum(c*pair.get((k, i), 0) for (i, k), c in pair.items())
            self.assertEqual(total, expected)
            self.assertNotEqual(total, exact)

    def test_directed_powers(self):
        for x in [Q(0), Q(1, 3), Q(19, 20), Q(1)]:
            for k in (0, 1, 8, 13):
                exact = crossover.SCALE*x**k
                self.assertLessEqual(crossover._power(x, k, False), exact)
                self.assertGreaterEqual(crossover._power(x, k, True), exact)
        with self.assertRaises(ValueError):
            crossover._row_bounds(Q(3, 2))

    def test_signed_differences_and_interpolation(self):
        # Recover a synthetic mixed-count law without a transfer.
        p = [Q(1, 8), Q(1, 4), Q(5, 8)] + [Q(0)]*20
        def evaluate(z):
            value = sum(c*z**i for i, c in enumerate(p))*crossover.SCALE
            self.assertEqual(value.denominator, 1)
            return value.numerator, value.numerator
        bounds = loop_distance._probabilities(evaluate)
        for target, (lo, hi) in zip(p, bounds, strict=True):
            self.assertLessEqual(lo, target)
            self.assertLessEqual(target, hi)
        for k in (1, 2):
            h = Q(1, 32)
            result = crossover._difference([evaluate(j*h) for j in range(k+1)])
            self.assertEqual(result[0], result[1])
            self.assertGreaterEqual(result[0], p[k]*factorial(k)*h**k)
        self.assertEqual(loop_distance._distance([(x, x) for x in p], (Q(0), Q(0))),
                         (Q(7, 8), Q(7, 8)))


if __name__ == "__main__":
    unittest.main()
