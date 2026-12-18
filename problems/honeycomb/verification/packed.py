"""Second finite-lattice implementation using Python integers and vertex masks."""
from math import comb
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def strips(width, length, horizontal, phase, order):
    if (not isinstance(width, int) or not isinstance(length, int)
            or width < 1 or length < 1 or phase not in (0, 1)
            or not isinstance(order, int) or order < 0):
        raise ValueError("invalid strip parameters")
    # Pack each coefficient in a digit large enough for ANY subset of k edges.
    edges = 3*width*length//2
    bits = comb(edges, min(order,edges//2)).bit_length()
    digit = (1 << bits)-1
    truncate = (1 << (bits*(order+1)))-1
    dp = {0: 1}
    for line in range(length):
        for pos in range(width):
            # Bit zero denotes the current vertex. A dimer marks its later
            # endpoint occupied immediately, so collisions are rejected now.
            vertical = (pos+line)%2 == phase
            across = horizontal or vertical
            along = (not horizontal or vertical) and pos+1 < width
            targets = []
            if across and line+1 < length:
                targets.append(1 << width)
            if along:
                targets.append(2)
            nxt = {}
            for mask, count in dp.items():
                rest = mask >> 1
                nxt[rest] = nxt.get(rest,0) + count
                if not mask & 1:
                    shifted = (count << bits) & truncate
                    for bit in targets:
                        if not mask & bit:
                            dest = rest | (bit >> 1)
                            nxt[dest] = nxt.get(dest,0) + shifted
            dp = nxt
        # No open edge at this cut gives the free-boundary prefix.
        yield [(dp[0] >> (k*bits)) & digit for k in range(order+1)]


def expansion(order):
    # Accumulate both translations of every rectangle, then undo embeddings
    # by subtraction, in increasing bounding-box size.
    limit = order+2
    split = limit//3
    boxes = {}
    for horizontal in [True, False]:
        for width in range(1, (split if horizontal else limit-split-1)+1):
            for phase in [0,1]:
                polys = strips(width, limit-width, horizontal, phase, order)
                for length,z in enumerate(polys, 1):
                    m,n = (width,length) if horizontal else (length,width)
                    if not horizontal and m<=split:
                        continue
                    values = boxes.setdefault((m,n), [0]*(order+1))
                    # Newton sums of the squared positive matching roots.
                    powers = [0]
                    for k in range(1,order+1):
                        powers.append((-1)**(k-1)*k*z[k] + sum(
                            (-1)**(j-1)*z[j]*powers[k-j] for j in range(1,k)))
                        values[k] += powers[k]
    result = [1]+[0]*order
    for m,n in sorted(boxes):
        exact = boxes[m,n]
        for a in range(1,m+1):
            for b in range(1,n+1):
                if (a,b) != (m,n):
                    for k,w in enumerate(boxes[a,b]):
                        exact[k] -= (m-a+1)*(n-b+1)*w
        if any(exact[:m+n-2]):
            raise ArithmeticError("cluster below minimum order")
        for k,w in enumerate(exact):
            result[k] += w
    return result


if __name__ == "__main__":
    order = int(sys.argv[1]) if len(sys.argv)>1 else 28
    if not 2 <= order <= 42:
        raise ValueError("expected order 2 to 42")
    expected = [int(v) for file in ("moments.txt","moments-29-42.txt")
                for v in (ROOT/file).read_text().split()]
    actual = expansion(order)
    if actual != expected[:order+1]:
        raise ArithmeticError("moment mismatch")
    print(f"Packed integer audit passed through order {order}")
