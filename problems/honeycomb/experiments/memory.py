"""Exploratory certificate trials. Run from the problem directory with -m."""
from fractions import Fraction as Q

from support import suffix_graph, upper_certificate


if __name__ == "__main__":
    for memory in (5,9,11,13,15,17):
        rows = suffix_graph(memory)
        for bound in (Q(389,50),Q(779,100),Q(391,50)):
            try:
                upper_certificate(rows,bound,230,10**6)
            except ArithmeticError:
                continue
            print(f"{memory}  {len(rows)} states  first successful bound {bound}")
            break
        else:
            print(f"{memory}  no certificate with these parameters")
