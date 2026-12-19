"""Cross-check the five-entry lemma at s=11 by a full Cartesian product."""
from itertools import product

from verification.five import TARGET
from verification.test_notice import pairs


def survivors():
    # Shorten only to the common horizon, retaining both orientations.
    pool = [(h, b) for h in range(16, 25) for b in range(2, h-1)]
    rows = [[(d, a) for a in range(1, d)] for k, d in TARGET]
    masks = {}
    for target, choices in zip(TARGET, rows):
        for x in choices:
            permit = hit = 0
            for i, y in enumerate(pool):
                event = next(pairs((x, y)), None)
                if not event or event[1] != x[0] or event[0] >= target[0]:
                    permit |= 1 << i
                if event and event[:2] == target:
                    hit |= 1 << i
            masks[x] = permit, hit
    for xs in product(*rows):
        a, b, c, d, e = [masks[x][0] for x in xs]
        common = a & b & c & d & e
        if common and all(common & masks[x][1] for x in xs) and all(
                any(t <= k and g >= h for t, g in TARGET) for k, h, *_ in pairs(xs)):
            yield xs


if __name__ == '__main__':
    for rows in survivors():
        print(rows)
