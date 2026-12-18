# Compressing and bracketing the finite-memory tree

Write T for the honeycomb self-avoiding path tree and T_D for the
relaxation forbidding returns at separations ≤ D. The [earlier window
proof](extension.md) bounds ρ(T_D) between ρ(T) and sec(π/(D+2))ρ(T).
We use an equivalent smaller state graph and show how to bound the
relaxed norm from both sides. The two trees have different lower tests.

## Encoding cycles

In the two-layer cubic representation a walk is a sequence of axes
0,1,2 with alternating signs. For D ≥ 2 immediate reversal is forbidden.
After the first edge, encode a turn by whether the new axis differs
from the last by +1 or −1 modulo 3. The two choices always exist before
testing for older repeats. A permutation of axes gives the same turn
word or its bitwise complement. Changing the initial layer reverses all
step signs, which preserves every collision.

If a walk violates the memory rule, a shortest violating segment is
a simple cycle of length at most D. Conversely any such segment violates
the rule. After excluding immediate reversals, it therefore suffices to
forbid the turn words of simple cycles, using l−1 turns for l edges.
[cycles.py](cycles.py) enumerates these by fixing axis 0 and first turn
+1, using complement symmetry. It forbids revisiting a vertex except
for the final return to the origin. The distance test only prunes when
even the cubic-grid Manhattan distance exceeds the remaining length.
All starting points on a cycle and traversal directions are allowed
through this normalized enumeration.

Keep the longest suffix that is a proper prefix of some forbidden
word, allowing complementation. The empty suffix is allowed. After
appending a turn, every possible new match has a prefix one bit
shorter which was already a suffix, so it suffices to extend the stored
suffix. Test suffixes in decreasing length. A proper prefix is itself
a simple path and cannot hide a shorter completed forbidden suffix.
Normalize each trial by complementing if needed. A match to a full
word rejects the transition. Complementation may interchange the next
two choices, so keep both children with multiplicity. The root has
three identical first-edge children with the empty turn word.

A further exact reduction starts with all states in one class. Replace
each class label by the sorted multiset of its children's current labels,
assigning equal signatures the same new integer. By induction after j
rounds equal labels mean isomorphic forward trees truncated to depth j.
These partitions only refine. At stabilization one can pair children in
each class recursively, yielding isomorphic infinite rooted trees. The
code numbers classes by first encounter, so unchanged partitions also
have unchanged labels. Only the root has three children and its class
is numbered zero.

| D | Full suffix states | Cycle prefix states | Stable classes |
|---:|---:|---:|---:|
| 6 | 17 | 6 | 6 |
| 10 | 225 | 34 | 34 |
| 14 | 2,950 | 219 | 200 |
| 18 | 37,640 | 1,606 | 1,351 |
| 24 | unmeasured | 36,937 | 29,759 |

For even D from 6 through 18, simultaneous refinement of the two
disjoint state graphs puts their roots in the same class. This checks
all depths, beyond the finite direct path tests. To repeat the size
comparison run `python3 -m experiments.cycles` from this directory.
The D=24 calculation uses 6,621 normalized forbidden words.

## The best possible edge inequalities on a fixed state graph

Suppose a locally finite nontrivial rooted tree has finitely many
reachable types with prescribed child multisets. Give the root a
separate type that never occurs below it. For L>0 write S_i for the
sum of positive y over children, counting multiplicity. Then

    ρ² ≤ L  if and only if  S_root ≤ 1 and L y_i (1−S_i) ≥ 1
                           for some y on all nonroot types i.

Sufficiency is the edge quadratic-form estimate of the earlier proof.
For necessity first take λ=√L > ρ. On the forward tree of each type
let g_i be the diagonal element at its root of (λI−A_i)⁻¹. The operator
is strictly positive and invertible since each forward tree is a
subtree. Eliminating all child blocks gives

    g_i = 1/(λ−Σ_child g_child).

Hence y_i=g_i/λ solves the nonroot inequalities with equality and
the root sum is strictly below one. Every nonroot type occurs as a
child, so y_i ≤ 1 and y_i ≥ 1/L. At λ decreasing to ρ, finite-dimensional
compactness gives a limit satisfying the closed inequalities with
positive y. This proves the equivalence including the threshold.
The resolvent recursion is standard, see [literature](literature.md).

Together with the window proof this also gives a hierarchy of upper
bounds on the original path-tree norm. For fixed D, every L strictly
above the relaxed threshold admits a rational witness. Apply the strict
resolvent construction at an intermediate value between the threshold
and L. At L every inequality then has slack, so small rational
perturbations preserve them.

## Exact checks at D = 24

- At L=7.774 the [integer verifier](support.py) checks every inequality
  on the quotient using scale 10^8 and 600 updates rounded up, followed
  by direct substitution. This bounds both trees from above.
- At L=7.772, start nonroot lower estimates at zero. The map
  y_i ↦ 1/[L(1−S_i)] (updating all coordinates simultaneously) is
  increasing on the admissible domain. Flooring each new value to a
  multiple of 10^−8 preserves a componentwise lower estimate for **any**
  feasible vector. A nonroot sum ≥1 or a root sum >1 therefore proves
  infeasibility. [The code](cycles.py) detects a contradiction within
  300 updates. Necessity gives ρ(T_24)² > 7.772. Failure of the
  upward iteration alone would not prove this.
- For T itself, use the [signed moment test](extension.md) with
  c=7.757649 and a monic polynomial of degree 28, now using M_58.
  Its exact negative integral gives ρ(T)² > 7.757649. The test uses
  the new moments. The geometric upper certificate uses none of them.

Consequently the squared radii satisfy

    7.757649 < ρ(T)²    ≤ 7.774,
    7.772    < ρ(T_24)² ≤ 7.774.

Only the upper endpoint enters the [entropy replay](high_order.py).
It uses the prior Radau argument with 29 interior nodes per endpoint
and outward rounding at 24 decimal places. The earlier 84-term tail
still suffices, as checked by the endpoint-bin tests. The independent
Hermite check uses rational nodes on the 10^−14 grid.
