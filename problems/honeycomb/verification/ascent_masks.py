"""Second first-arrival table, via scalar recursions along horizontal rays."""
from functools import lru_cache
import sys

from verification.ascents import parse


def reconstruct(depth, budget, unit):
    stride = 2*depth+1
    center = 1 << (depth*(stride+1))
    square = unit**2
    # Relative ball with the parity at remaining depth d. The initial
    # vertex has its vertical neighbor below, and total depth is even.
    balls = [center]
    for d in range(1, depth+1):
        prev = balls[-1]
        vertical = prev << stride if d % 2 else prev >> stride
        balls.append(center | (prev << 1) | (prev >> 1) | vertical)

    def children(d, mask, y, k):
        mask |= center
        sign = 1 if d % 2 else -1
        for shift, step in ((1, 0), (-1, 0), (stride*sign, sign)):
            moved = mask >> shift if shift > 0 else mask << -shift
            height = y+step
            # The unknown boundary is height+k+1 rows below this child.
            memory = k if k is not None and height+k < (d+1)//2 else None
            yield d-1, moved & balls[d-1], height, memory

    def scale(lo, hi, a, b):
        return lo**2*a//square, min(hi, -(-hi**2*b//square))

    @lru_cache(maxsize=120000)
    def scalar(d, mask, y, k):
        # Compute vacancy and total hit mass without separating destinations.
        if mask & center:
            return 0, 0, 0, 0
        if k is not None and y < -k:
            cap = -(-unit//6)
            for _ in range(k+1):
                cap = -(-27*cap//100)
            return 0, unit, 0, cap
        if not d:
            return unit//3, unit, unit//3 if y == 1 else 0, unit if y == 1 else unit//4
        a = b = unit
        c = e = 0
        for args in children(d, mask, y, k):
            l, u, v, w = scalar(*args)
            a += l
            b += u
            c += v
            e += w
        lo, hi = square//b, -(-square//a)
        if y == 1:
            return lo, hi, lo, hi
        return (lo, hi) + scale(lo, hi, c, e)

    def ray(d, mask, y, k, sign):
        if not d:
            return {0: (0, unit//4)}
        lo, hi, _, _ = scalar(d, mask, y, k)
        right, left, vertical = children(d, mask, y, k)
        values = ray(*(left if sign < 0 else right), sign)
        # The vertical branch either achieves the target immediately
        # or dips, in which case every success resets the history.
        _, _, c, e = scalar(*vertical)
        x = depth-d
        key = sign*x if x % 2 and x < budget else 0
        p, q = values.get(key, (0, 0))
        values[key] = p+c, q+e
        return {i: scale(lo, hi, a, b) for i, (a, b) in values.items()}

    def row(word):
        mask = center >> stride
        dx = 0
        for j, run in enumerate(word, 1):
            left = min(dx-run, dx)
            segment = (1 << (abs(run)+1))-1
            mask |= segment*(center >> (stride*j-left))
            dx -= run
        root = depth, mask, 0, len(word)
        lo, hi, _, _ = scalar(*root)
        right, left, _ = children(*root)
        r, s = ray(*right, 1), ray(*left, -1)
        for i in (0, *range(1-budget, budget, 2)):
            a, b = r.get(i, (0, 0))
            c, e = s.get(i, (0, 0))
            yield lo*(a+c)//unit, -(-hi*(b+e)//unit)

    return row


if __name__ == "__main__":
    unit, budget, rows = parse(sys.stdin)
    replay = reconstruct(20, budget, unit)
    for word, endpoints in rows.items():
        if list(replay(word)) != endpoints:
            raise ArithmeticError(f"mask mismatch for {word}")
    print(f"All {len(rows)*(budget+1)} transition intervals matched")
