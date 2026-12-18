"""Recover moments from residues by bounding monic Chebyshev integrals."""
import sys


def lift(residues, bits=64):
    if not isinstance(bits, int) or bits < 1:
        raise ValueError("modulus width must be a positive integer")
    modulus = 1 << bits
    if not residues or residues[0] != 1 or any(not 0 <= r < modulus for r in residues):
        raise ValueError("invalid residues")
    m = [1]
    prev, curr = [2], [-4,1]
    for k, residue in enumerate(residues[1:],1):
        bound = 2**(k+1)
        if 2*bound >= modulus:
            raise ValueError("insufficient modulus for unique lifting")
        correction = sum(a*b for a,b in zip(curr,m))
        integral = (residue+correction+bound)%modulus-bound
        if integral > bound or not 0 <= integral-correction <= 8**k:
            raise ArithmeticError(f"support violation at order {k}")
        m.append(integral-correction)
        prev, curr = curr, [a-4*b-4*c for a,b,c in
                            zip([0]+curr,curr+[0],prev+[0,0])]
    return m


if __name__ == "__main__":
    for moment in lift([int(line) for line in sys.stdin]):
        print(moment)
