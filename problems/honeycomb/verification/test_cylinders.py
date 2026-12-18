"""Check both strip orientations against graph deletion and subset sums."""

from fractions import Fraction
from functools import cache
import os
import subprocess
import unittest

from cylinders import certificate, enclosure, endpoints, log_bounds, ratios


def torus(h, n):
    adjacency = [0] * (h*n)
    for i in range(h):
        for j in range(n):
            v = i*n+j
            adjacency[v] = (1 << (i*n+(j+1) % n)) | (1 << (i*n+(j-1) % n))
            other = i+1 if (i+j) % 2 == 0 else i-1
            adjacency[v] |= 1 << ((other % h)*n+j)

    @cache
    def count(mask):
        if not mask:
            return 1
        bit = mask & -mask
        rest = mask ^ bit
        options = adjacency[bit.bit_length()-1] & rest
        total = count(rest)
        while options:
            total += count(rest ^ (options & -options))
            options &= options-1
        return total

    return count((1 << (h*n))-1)


def row_trace(h, n):
    # Enumerate subsets of cycle edges on each row with specified sites blocked.
    size = 1 << (n//2)
    sites = [sum(((m >> i) & 1) << (2*i) for i in range(n//2))
             for m in range(size)]
    ends = []
    for m in range(1 << n):
        shifted = ((2*m) % (1 << n)) | (m >> (n-1))
        if not m & shifted:
            ends.append(m | shifted)
    a = [[sum(not e & (u | (v << 1)) for e in ends) for v in sites] for u in sites]
    b = [[sum(x*y for x, y in zip(row, col)) for col in a] for row in a]
    power = b
    for _ in range(h//2 - 1):
        power = [[sum(x*y for x, y in zip(row, col)) for col in b] for row in power]
    return sum(power[i][i] for i in range(size))


def transfer(v, h):
    # Sum over all incoming subsets of available sites.
    sums = v.copy()
    for j in range(h):
        bit = 1 << j
        for mask in range(1 << h):
            if mask & bit:
                sums[mask] += sums[mask ^ bit]
    # Allow every compatible subset of vertical dimers.
    for j in range(0, h, 2):
        pair = 3 << j
        for mask in range(1 << h):
            if mask & pair == pair:
                sums[mask] += sums[mask ^ pair]
    # Complement the rotated outgoing set to obtain available sites.
    return [sums[len(v)-1 - ((2*i) % len(v) + (i >> (h-1)))] for i in range(len(v))]


def trace(h, n):
    total = 0
    for i in range(1 << h):
        v = [0] * (1 << h)
        v[i] = 1
        for _ in range(n):
            v = transfer(v, h)
        total += v[i]
    return total


def subset_ratios(h, truncate):
    v = [1 << 99] * (1 << h)
    for _ in range(36):
        v = transfer(v, h)
        if truncate:
            shift = max(v).bit_length() - 100
            v = [w >> shift for w in v]
    q = [Fraction(a, b) for a, b in zip(transfer(v, h), v)]
    return min(q), max(q)


class Cylinders(unittest.TestCase):
    def test_row_gram(self):
        for h, n in ((4, 4), (4, 6), (6, 4), (4, 8), (6, 6)):
            self.assertEqual(row_trace(h, n), torus(h, n))

    def test_rotation_closes(self):
        for h, n in ((4, 4), (4, 8), (6, 6)):
            self.assertEqual(trace(h, n), torus(h, n))
        # An even column count alone need not undo the rotation.
        self.assertNotEqual(trace(4, 6), torus(4, 6))

    @unittest.skipUnless(os.environ.get("CYLINDER"), "run bash verify-cylinders.sh")
    def test_ratios(self):
        def replay(h):
            line = subprocess.check_output([os.environ["CYLINDER"], str(h)], text=True)
            return ratios(line, h)

        for h in range(4, 13, 2):
            self.assertEqual(replay(h), subset_ratios(h, True))
        for h in (2, 5, 26):
            with self.assertRaises(subprocess.CalledProcessError):
                replay(h)

    def test_untruncated(self):
        small = enclosure(12, subset_ratios(10, False), subset_ratios(12, False))
        self.assertEqual(endpoints(small),
                         (581700366285467678146531, 581700366379830097715832))

    def test_exponential_bins(self):
        # Check the actual floor and ceiling without the logarithm series.
        def exp_bounds(x):
            self.assertTrue(0 <= x < 14)
            value = term = Fraction(1)
            for j in range(1, 101):
                term *= x / j
                value += term
            return value, value + term * x / (101 - x)

        data = certificate()
        for h in (10, 12, 22, 24):
            a, b = endpoints(enclosure(h, data[h-2], data[h]))
            for k, factor, ratio in ((a, 2, data[h][0] / data[h-2][1]),
                                     (b-1, h, data[h][1])):
                self.assertLess(exp_bounds(Fraction(k*factor, 10**24))[1], ratio)
                self.assertGreater(exp_bounds(Fraction((k+1)*factor, 10**24))[0], ratio)

    def test_rounding(self):
        self.assertEqual(log_bounds(1), (0, 0))
        lo, hi = log_bounds(2)
        self.assertLess(Fraction(693147180559945309, 10**18), lo)
        self.assertLess(hi, Fraction(693147180559945310, 10**18))
        with self.assertRaises(ValueError):
            log_bounds(Fraction(1, 2))
        with self.assertRaises(ValueError):
            enclosure(12, (3, 2), (4, 5))
