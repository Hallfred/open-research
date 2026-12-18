"""Measure compression against the full suffix construction where feasible."""
from cycles import cycle_graph, quotient
from support import suffix_graph

if __name__ == "__main__":
    for limit in range(6,27,2):
        rows = cycle_graph(limit)
        reduced,_ = quotient(rows)
        sizes = [limit, len(rows), len(reduced)]
        if limit<=18:
            reference = suffix_graph(limit-1)
            offset = len(rows)
            union = rows+[[j+offset for j in row] for row in reference]
            _,classes = quotient(union)
            if classes[0]!=classes[offset]:
                raise ArithmeticError("rooted tree disagreement")
            sizes.append(len(reference))
        print(*sizes)
