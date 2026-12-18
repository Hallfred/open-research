"""Second correlation calculation with integer masks and cached subtrees."""
from functools import lru_cache

SCALE = 2**40


def solve(depth=30):
    if depth <= 0 or depth % 2:
        raise ValueError("expected a positive even depth")
    stride = 2*depth+1
    root = 1 << (depth*(stride+1))
    balls = [root]
    for radius in range(1, depth+1):
        b = balls[-1]
        vertical = b >> stride if radius % 2 else b << stride
        balls.append(root | (b << 1) | (b >> 1) | vertical)

    @lru_cache(maxsize=180000)
    def evaluate(d, y, past):
        # d has the parity of the site. At odd target rows this also
        # identifies whether the column is even.
        if d == 0:
            return SCALE//3, SCALE, 0, SCALE//4, 0, SCALE//4, 0, SCALE//4
        low = high = SCALE
        l3 = h3 = int(y == 3 and d % 2)*SCALE
        l5 = h5 = int(y == 5 and d % 2)*SCALE
        l7 = h7 = int(y == 7 and d % 2)*SCALE
        past |= root
        vertical = (y-1, past << stride) if d % 2 else (y+1, past >> stride)
        for z, mask in ((y, past >> 1), (y, past << 1), vertical):
            if mask & root:
                continue
            a, b, c, e, f, g, i, j = evaluate(d-1, z, mask & balls[d-1])
            low += a
            high += b
            l3 += c
            h3 += e
            l5 += f
            h5 += g
            l7 += i
            h7 += j
        square = SCALE**2
        left, right = square//high, -(-square//low)
        return (left, right,
                left*left*l3//square, min(right, -(-right*right*h3//square)),
                left*left*l5//square, min(right, -(-right*right*h5//square)),
                left*left*l7//square, min(right, -(-right*right*h7//square)))

    result = evaluate(depth, 0, 0)
    evaluate.cache_clear()
    return result


if __name__ == "__main__":
    _, _, l3, h3, l5, h5, l7, h7 = solve()
    print(3, l3, h3, SCALE)
    print(5, l5, h5, SCALE)
    print(7, l7, h7, SCALE)
