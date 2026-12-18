"""Replay the order-58 candidates from stored moments and the cycle certificate."""
from fractions import Fraction as Q
from pathlib import Path

from cycles import check_cycles, LOWER_24
from extended import extended_moments
from radau import enclosure
from support import check_lower


def high_moments():
    m = extended_moments()
    m.extend(map(int,Path(__file__).with_name("moments-49-58.txt").read_text().split()))
    if len(m)!=59:
        raise ValueError("expected M0 through M58")
    return m


if __name__ == "__main__":
    m = high_moments()
    upper = check_cycles()
    lower = check_lower(m,Q(7757649,10**6))
    print(f"{lower} < squared spectral radius <= {upper}")
    print(f"{LOWER_24} < squared radius with memory 24 <= {upper}")
    for support in (8,upper):
        a,b = enclosure(m,24,support=support)
        print(f"58  [0,{support}]  [0.{a:024d}, 0.{b:024d}]")
