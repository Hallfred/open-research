"""Replay the new spectral and entropy bounds on the stored moment data."""
from pathlib import Path

from radau import enclosure, read_moments
from support import check_lower, check_upper


def extended_moments():
    data = read_moments()
    data.extend(map(int,Path(__file__).with_name("moments-43-48.txt").read_text().split()))
    if len(data)!=49:
        raise ValueError("expected M0 through M48")
    return data


if __name__ == "__main__":
    m = extended_moments()
    lower, upper = check_lower(m), check_upper()
    print(f"{lower} < squared spectral radius <= {upper}")
    for order, support in [(42,upper),(48,8),(48,upper)]:
        a,b = enclosure(m[:order+1],support=support)
        print(f"{order}  [0,{support}]  [0.{a:020d}, 0.{b:020d}]")
