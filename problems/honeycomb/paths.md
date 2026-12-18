# Weighing winding cycles by local deletion

For the [unit-activity honeycomb problem](proof.md#quantity-and-limit),
the local candidate in natural-log units per vertex is

    0.581700366379569565962363075145 ≤ h ≤ 0.581700366379569565962363076130.

The result uses the height-28 [pressure](necklaces.md) and refines the
[winding argument](winding.md). It is independent of the separate
[all-height estimate](rate.md). Run `bash verify-necklaces.sh` for the
full check or `python3 problems/honeycomb/winding_paths.py` trusting
the stored pressure certificate.

## Partition of the sum

Keep H=28 and N=1024. For a simple cycle C write
w(C)=[Z(G−C)/Z(G)]². We bound P/N where P is the probability that
two matchings have an alternating cycle of odd vertical winding.
Use [equations (1) and (2)](winding.md#from-a-finite-probability-to-the-bulk)
to pass from P to the entropy with the same remainders and rounding.

Orient each cycle toward positive net height mH, m odd. Each specified
cycle occurs with probability 2w(C). Rooting at one prescribed upward
edge counts all cycles up to translation with multiplicity proportional
to their number of upward steps. More precisely, the total weight of
cycles with U upward steps, summed over the HN/2 possible upward roots,
is U times the unrooted sum. By translation all roots contribute equally.
Thus for this class the contribution of the first union-bound term to
P/N equals H/U times the rooted weight. This is at most the rooted
weight, with equality for m=1 and no downward steps.

For length L=2H+2t ≤ 192, use the following disjoint cases.

1. For m=1 with no downward steps and t ≤ 8, enclose the sum from
   both sides by sequential deletion. For larger t use the
   [monotone chord bound](winding.md#averaging-the-chord-cost-on-monotone-cycles).
2. For m=1 with exactly one downward step and t ≤ 19, root there
   instead. The multiplier is H since there is one such step.
3. For every remaining case bound the number of cycles by a filtered
   walk count and use the uniform chord estimate.

The tail beyond 192 is at most (2B)^193/(2(1−2B)) in P/N, as before.
Here W=0.2641, B=0.3172 and J=0.9912 have the same meaning as in
[the deletion inequality](winding.md#an-extension-inequality-for-a-deleted-set-of-cycles).

## Monotone cycles through length 72

After the fixed upward edge a cycle consists of H signed odd horizontal
runs separated by upward steps. The sum of the runs is zero. Each row
is visited once, and run lengths sum to H+2t. Every such word therefore
gives a simple cycle. Reflect columns to require a positive first run
and double the total.

[The local calculation](cycle_weights.py) deletes the cycle vertices
in word order. For the remaining graph F just before deleting v, set
R(F,v)=Z(F−v)/Z(F). The product telescopes to Z(G−C)/Z(G). Splitting
on the dimer at v gives

    R(F,v) = 1 / (1 + Σ_{u adjacent to v in F} R(F−v,u)).

This is the [standard vacancy recurrence](literature.md#local-cycle-estimates--2026-12-18).
The calculation keeps rigorous intervals even when different words
share only a partial description of F.

### What a row remembers

Put the current row at height zero and its incoming site at column
zero. The vertical edge there points down. At successive horizontal
sites the vertical direction alternates. The state records total
displacement x from the start of the first row, total extra pairs used,
and the previous three signed runs in reverse order (fewer at first).
These runs determine the deleted intervals in the preceding rows by
subtracting displacements starting at zero. The current row has exactly
its already processed prefix deleted.

For each vertex evaluate the recurrence to depth 11. A deleted child
contributes zero. A known present terminal child contributes an interval
[1/3,1], since at least its parent has been deleted. A site whose status
is unknown contributes [0,1] and ends that branch. The following
boundaries suffice to capture all uncertainty.

* With three stored rows, stop at relative row −4. With fewer stored
  rows any sites farther below belong to undeleted rows at the end
  of the torus.
* In row i (zero based) the first row reappears at height H−i. If
  that height is at least five, treat it as unknown. When it is
  at most four, the sites at columns −x and 1−x there are certainly
  deleted because the first run was positive. The sites to their
  right are unknown, those to their left present. Stop at unknown
  sites one row farther up.

Every path to omitted history must first meet one of these boundaries.
There is no horizontal aliasing since H+2t+22 < N. A depth-11 walk
cannot change height by H. The code caps the distance to the upper
boundary at 12, outside the explored ball.

The binary masks represent a 23 by 23 square relative to the current
root. Before descending a step, add the root to the deleted set,
recenter both masks on the child and intersect with the child's
remaining graph ball. Every such ball lies in the previous one.
In the packed shifts a bit spilling across a row cannot enter this
smaller ball since the horizontal radius there is at most ten.
Cached arguments include both masks, depth and vertical direction.

### Exact interval arithmetic

Vacancy bounds use integers in units of 2^−25. Apply the decreasing
reciprocal in reverse endpoint order with floor and ceiling division.
For a signed run k, multiply the bounds for |k|+1 vertices and square.
The product of the squared integer numerators has denominator
2^(50(|k|+1)). Outward division by 2^(48|k|+2) puts the result in
units of 2^(−48−2|k|).

The dynamic program adds products of row bounds for paths ending in
the same state. All factors are nonnegative. The accumulated denominator
depends only on row count and total run length, so it is common at
each merge. Discard a prefix only when the remaining length budget
cannot cancel its displacement, and require closure at the last row.
At fixed t the denominator is 2^(48H+2(H+2t)). The independently
derived [composition count](winding.md#averaging-the-chord-cost-on-monotone-cycles)
must agree before using a sum.

Let l and u be the summed lower and upper weights and let n_t be the
rooted counts. The upper contribution is u. For the lower bound use
the first two inclusion-exclusion terms on this subfamily alone.
For disjoint events the joint weight is at most 4B^(L₁+L₂) by the
union deletion bound. Cycles sharing a vertex are incompatible.
The unrooted sum of 2B^L is N times the rooted sum of B^L. Hence

    P/N ≥ l − (N/2) (Σ_{t=0}^8 n_t B^(2H+2t))².

## One downward step

Use local coordinates centered at the top of the unique downward edge.
This translates an odd-parity site to the origin. The downward edge
goes from (0,0) to (0,−1) in these coordinates. Four successive runs s,u,v,r traverse
the two exceptional rows. The downward edge occurs between u and v.
The horizontal intervals, including endpoints, are

    row  0      [−u,0]         [v,v+r]
    row −1      [−u−s,−u]      [0,v].

Intervals are unoriented. Runs u,v have nonzero even lengths because
they reverse the vertical direction. Runs s,r have odd lengths.
The other H−2 rows have one odd run each. Reject intersecting
intervals on the same row. This is sufficient for simplicity because
all other rows are separate and the total length is less than N.

Count a horizontal chord for each pair of adjacent disjoint intervals
on one row. Between the two rows count common even columns, excluding
the three used vertical edges at −u,0,v. This gives c known chords.
The minimum total length is 2H+6. If the four runs use b extra pairs
above their minima, the remaining d=t−3−b pairs belong to the regular
rows. [The replay](winding_paths.py) groups the four runs by 3+b,
absolute displacement and c, including both reflected signs. The
remaining word multiplicity follows by allocating positive and negative
extra pairs as in the monotone count, with the required net displacement
in place of zero. Empty sets of runs receive exactly zero extra pairs.

At most min(t−c,2d) additional chords are possible. The first bound
uses the [global chord cap](winding.md#geometry-for-short-simple-cycles).
The second counts the available internal sites on the regular rows.
The regular rows are exchangeable even conditional on their total
displacement. For g=H−2 rows holding d pairs, the expected number of
extra chords between consecutive regular rows is at most d(d−1)/g.
Indeed a pair of adjacent rows with i,j extra pairs allows at most
ij chords. Sum over g−1 adjacent pairs and average over all g(g−1)
ordered pairs. The two interfaces with the exceptional rows contribute
at most 2d/g in expectation. Bound the convex cost W^L(B/W)^(2c')
by its secant from c to c+min(t−c,2d) using this mean bound for c'−c.
When the endpoints coincide use the cost itself. The contact factor
is J^max(0,2H−2t+4) since there are H+2 vertical steps.

## Walk bound for the remainder

Start upward. Each nonbacktracking step turns one sixth of a revolution
left or right. Five consecutive equal turns close a hexagon and repeat
a vertex. Reject these prefixes. Require a horizontal last step since
the root already uses the vertical edge, column displacement zero and
height a positive odd multiple of H. Discard a prefix if even alternating
vertical and horizontal steps cannot reach H by length 192.

The table stores height, direction, last turn, streak length and
downward count capped at two. Horizontal positions are coefficients
packed in base 2^192, starting at position 192. At most 191 horizontal
steps are possible and at most 2^191 words contribute, so no digit
carries or shifts past the low end. The program removes the two
separately treated classes from the walk counts. It checks equality
for the monotone class and verifies at least H+1 upward roots per
downward-rooted cycle in the second class. All other walks receive
the uniform upper weight J^max(0,2H−2t) W^(2H) B^(2t).

[Tests](verification/test_winding_paths.py) repeat a selection of
deletions with explicit torus coordinates, full history and finer
rounding. They enumerate simple one-descent cycles directly at height
six and compare the filter with unpacked counts tracking visited sites
at height four. The [stored endpoints](expected-paths.txt) are from the initial
fixed-parameter replay. See [results](results.md) for status.

## Second implementation of the path calculation

Run `bash verify-paths.sh` for [a separate reconstruction](verification/path_audit.py).
It reads the stored height-28 pressure certificate. Run
`bash verify-necklaces.sh` to regenerate that input.

- Build words from the last run back to the first, requiring a negative
  first run. Under reflection the two known deleted columns across the
  seam are now the starting column and its left neighbor. When prepending
  run i, settle the weight of run i+3. Its three predecessors are now
  known, and closure places the origin relative to that row at the sum
  of all runs from i+3 onward. Earlier states merge only when the remaining
  displacement, budget used and three pending runs agree. Settle the
  first three rows after closing. This gives exactly the original
  deletion order within each weight, despite the reverse enumeration.
- The [grid recursion](verification/row_grid.cpp) marks and restores
  coordinates directly. Three previous runs span at most 19 columns,
  the origin is at most 44 columns away, and the search from a site
  of the current run extends at most 11 steps. Vertical distance seven
  is unreachable. The grid covers ±64 columns and ±12 rows. Four times
  the fixed scale and its square plus four scales fit in 32 and 64
  unsigned bits respectively. Python handles the products over sites.
- For each of the two-row blocks trace the four signed runs. The four
  indices i<j<k<m chosen in 0,…,19 encode extra pairs i, j−i−1,
  k−j−1 and m−k−1. Check the cardinality of the vertex set and count
  all induced edges less the 2m+3 traversed edges. Count regular runs
  by prepending one signed length at a time.
- Filter walks by forbidden direction strings. The rotations of URRDLL
  and ULLDRR traverse every oriented elementary hexagon, where U, R,
  D, L denote up, right, down, left. Also exclude immediate reversals.
  The longest suffix that is a proper prefix of a forbidden string
  determines all future exclusions. Pack heights −96,…,96 in base
  2^192, with at most 2^191 walks. Vertical steps cannot be consecutive.
- Reconstruct the pressure grid by bisection using the exponential
  series through degree 120 and twice the first omitted term as a tail
  bound (the argument is between 16 and 17). Convert whole-torus log
  counts to per-vertex bounds at the end. Compare the class sums,
  both full rational probability bounds and the pressure grid before
  comparing the rounded interval.

This checks two implementations of the same inequalities. It inherits
the assumptions of the contact estimate, root counting and double cover.
