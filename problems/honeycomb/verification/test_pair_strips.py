"""Finite regression checks for the two-strand strip and the gluing proof."""

import unittest

from verification import pair_strips as strips


class PairStripTests(unittest.TestCase):
    def test_excursions(self):
        strips.checks()

    def test_direct_path_counts(self):
        strips.audit()

    def test_rate_brackets(self):
        for width, size, lo, hi in [
            (4, 1, 14413682, 14413683), (6, 12, 16209921, 16209922),
            (8, 99, 16833968, 16833969), (10, 700, 17139828, 17139880),
        ]:
            with self.subTest(width=width):
                n, pair, square, relative = strips.solve(width)
                self.assertEqual((n, pair), (size, (lo, hi)))
                self.assertLess(hi, square[0])
                self.assertLess(relative[1], 10**9)

    def test_buffer(self):
        self.assertEqual(strips.solve(8, 2)[:2], (16, (6453307, 6453308)))


if __name__ == "__main__":
    unittest.main()
