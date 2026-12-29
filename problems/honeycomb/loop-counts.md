# Counting winding cycles on an elongated honeycomb torus

**Working derivation, 29 December 2026.** The scripts use integer arithmetic
for the counts or bounds. The short sweep converts ratios to floating point
for display. The large calculation rounds its final bounds outwards. These
are finite checks at height four. Increasing the width at this one height
cannot establish a joint limit as both dimensions grow.

Use the unit-activity brick-wall honeycomb torus of even height $H=4$ and
even width $N\ge 4$. Every horizontal edge is present. A vertical edge
joins row $y$ to $y+1$ in column $x$ when $x+y$ is even, with coordinates
read modulo the periods. Overlay an ordered pair of independently uniform
matchings. Write $W$ for the number of simple cycle components crossing
the vertical seam (between rows $H-1$ and 0) oddly. Every such cycle has at
least $H$ vertical edges and at least as many horizontal ones, so $W\le N/2$.

## Direct count

Run `python3 problems/honeycomb/verification/loop_counts.py` from the repository root with Python 3.10 or newer. The result is the
entire coefficient list of the polynomial $\sum_{M_1,M_2} z^W$ for each
even width through 20, available via `distributions(20)`.

Forget the two colours and give each edge multiplicity 0, 1 or 2, with sum
at each site at most two. Doubled edges are forced. The single edges form
paths and even cycles. Each nonempty path and each cycle has two alternating
colourings. A configuration with $t$ degree-one sites and $c$ such cycles
therefore represents exactly $2^{t/2+c}$ ordered pairs. Local enumeration
uses disjoint vertical pairs in a column. A pair has 46 choices, since a
vertical edge of multiplicity 0, 1 or 2 leaves respectively 6, 3 or 1 choices
for the two horizontal multiplicities at each of its ends.

Track only single-edge paths connecting two exposed stubs, with one bit
for the parity of vertical seam crossings. A path ending at a processed
degree-one vertex can never close. Each gluing identifies the shared stubs,
adds the bits modulo two along each connected component and pays $2z^b$
for every completed cycle of parity $b$. The reduced graph may have parallel
edges. Counting both is essential. Pay the path factor two for each pair of
degree-one vertices encountered. The parity left over after a block is
the parity of its total number of boundary singles, by handshaking.

In the short calculation retain both the starting and current boundaries.
Require matching end multiplicities and join corresponding stubs at the end.
Even row translations and reflection $y\mapsto1-y$ preserve both phases of
the graph and the parity of the winding of a closed cycle. Thus one starting
seam per orbit suffices after weighting by its orbit size. The coefficients
fit in base $2^{2HN+1}$ because each matching is specified by at most four
choices at each black vertex. All evaluations of the packed polynomial
use addition and multiplication, with decoding only after closing the torus.

An independent single-matching transfer checks the total count $T(H,N)^2$
and the constant coefficient $T(2H,N)$ from the double-cover identity.
Here $T$ counts matchings. For disjoint input and output masks the one-layer
entry is two to the number of untouched vertical pairs. For intersecting
masks it is zero. Packing a different digit for each starting mask recovers
the trace. The $4\times4$ result by increasing $W$ is
$(125522208,97024,32)$.

## A much longer torus

Run `python3 problems/honeycomb/verification/crossover.py` from the repository root. The chosen width, 18,830,
is the nearest even integer to $1/\Delta_4$ from the prior
pressure estimate. It targets $N\Delta_H\approx1$ in the notation
of [the boundary proof](boundary.md). The script takes this integer as given.
No bulk entropy, pressure or limiting law enters its calculation.

Let $F(z)=\mathbb E z^W$ for $0\le z\le1$. To avoid the large two-boundary
transfer, retain only the current boundary. Its states consist of the
multiplicities of the $H$ stubs and a partial pairing of its single stubs,
with one bit on each pair. All $S=201$ states are allowed, including redundant
ones. An unpaired single stub represents a path that has a degree-one
endpoint in the processed part. Use the parity of the current number of
single stubs as the carried bit. Each column flips it by the parity of its
number of degree-one sites, so a periodic trajectory pays exactly $2^{t/2}$
regardless of the initial value. In one column at most $H/2$ cycles can close,
since each uses at least two incoming stubs.

Let $B(z)$ be the product of the two column transfers in order and put
$A(z)=\operatorname{tr}(B(z)^{N/2})$. There are two corrections.

### 1. Loops winding horizontally

Fix a configuration of multiplicities on the torus and repeat it along the
horizontal axis, retaining vertical periodicity. For any given initial state
with matching multiplicities, the next state at each step is deterministic.

If no simple cycle winds nontrivially in the horizontal direction, every
component of single edges in this lift is a finite copy of a path or cycle
in the base. After processing more columns than the maximum component
length, no component can connect the current cut to the initial one. Thus
every initial pairing and its bits have been forgotten. The period map has
a constant sufficiently high power, hence exactly one fixed point. At that
periodic state every finite lifted cycle is counted at its last column,
with the correct parity. There is one such closure per base cycle per period.
The trace therefore supplies the exact contribution of this configuration.

In general the number of periodic states is at most $S$. Each has total
weight at most the number of ordered pairs represented by the configuration.
To see this, unroll $m$ periods of this periodic trajectory. Closures using
any artificial initial connection consume that connection, so there are at
most $H/2$ of them. Every other closure is a true finite cycle of the lift.
A base cycle of nonzero horizontal winding lifts to infinite paths, while
one of zero horizontal winding has one finite copy ending per period. Hence
if $d$ cycles are charged per period and $c$ is the base cycle count, then
$md\le mc+H/2$ for all $m$. This gives $d\le c$. The path factor is exact
and $z\le1$, proving the weight bound.

The probability of any horizontal winding cycle is small. For a specific
simple even cycle $C$ of length $\ell$, its probability is
$2[Z(G-C)/Z(G)]^2$, where $Z$ counts matchings. Restricting to matchings
separate on and off the cycle gives $Z(G)\ge Z(G-C)Z(C)$. The cycle count
is $\phi^\ell+\phi^{-\ell}$ for even $\ell$, with $\phi=(1+\sqrt5)/2$,
by the Fibonacci recursion. There are at most $3\cdot2^{\ell-1}$ candidate
walks of length $\ell$ from a vertex without immediate reversal. A horizontal
winding cycle has length at least $N$. Sum over vertices and lengths and use
$2/\phi^2<4/5$ to obtain

$$
\left|A(z)/T(H,N)^2-F(z)\right|
\le 15SHN(4/5)^N.
$$

### 2. Computing a trace through row sums

For each tilt choose a positive integer vector $v$ and calculate the exact
minimum $l$ and maximum $u$ of $(Bv)_i/v_i$. Conjugate $B$ to
$D_v^{-1} B D_v$ and divide each row by its sum to form the stochastic
matrix $P$. Entrywise it follows that $lP\le D_v^{-1}BD_v\le uP$. Take
powers and traces, obtaining

$$
l^k\operatorname{tr}(P^k)\le A(z)\le u^k\operatorname{tr}(P^k),
\qquad k=N/2.
$$

The script checks $P_{i,0}\ge1/8$ in every row, where 0 is the empty state.
Subtract this common mass at each step. The total variation distance between
two probability rows contracts by a factor at most $7/8$. Comparing each row
of $P^k$ with any stationary distribution and summing the diagonal yields
$|\operatorname{tr}(P^k)-1|\le S(7/8)^k$. The vector is found by truncated
integer iteration. Its accuracy is immaterial since the script checks the
ratios and common mass again without truncation.

Put $D=2^{540}$. Both error terms are checked to be at most $1/D$. Thus
replacing $F(z)$ by $A(z)/A(1)$ costs at most $4/D$. Replacing the trace
ratio by the interval between $(l_z/u_1)^k$ and $(u_z/l_1)^k$ costs at most
a further $4/D$, since the ratio of the two normalized stochastic traces lies
between $(D-1)/(D+1)$ and its reciprocal, and the upper power is checked
to be at most one. Repeated squaring rounds each lower product down and
each upper product up on the grid of spacing $1/D$.

### Recovering coefficients and moments

For $r=1,2$, divide the $r$th backward difference at 1 by $h^r$ with
$h=2^{-100}$. This averages $F^{(r)}$ within $rh$ of one. All derivatives
are nonnegative on $[0,1]$ and $F^{(r+1)}\le (N/2)^{r+1}$. The difference
therefore underestimates the factorial moment by at most
$rh(N/2)^{r+1}$. For the coefficient of $z^r$ take the forward difference
at zero with $h=2^{-64}$ and divide by $r!h^r$. Lower-degree terms vanish.
At each node the discarded higher-degree tail is at most $(rh)^{r+1}$
since the coefficients are probabilities. Allow $2^r$ times this bound
before division. All input intervals are combined with the signs of
their binomial coefficients.

| Statistic | Lower bound | Upper bound |
|---|---:|---:|
| $\mathbb E W$ | 1.999816551597 | 1.999816551598 |
| $\mathbb E[W(W-1)]$ | 3.999235186002 | 3.999235186003 |
| $\Pr(W=0)$ | 0.135358017096 | 0.135358017097 |
| $\Pr(W=1)$ | 0.270695387601 | 0.270695387602 |
| $\Pr(W=2)$ | 0.270672659673 | 0.270672659674 |
| $\Pr(W=3)$ | 0.180431894321 | 0.180431894322 |
| $\Pr(W=4)$ | 0.090206974720 | 0.090206974721 |
| $\Pr(W=5)$ | 0.036078919852 | 0.036078919853 |
| $\Pr(W=6)$ | 0.012024922529 | 0.012024922530 |
| $\Pr(W=7)$ | 0.003435269708 | 0.003435269709 |

The moments are close to 2 and 4 but the finite distribution is measurably
different from a Poisson law, even after matching its mean. This check uses
the same local overlay enumerator as the short sweep. Its generating
function is derived without using the formula for the void probability.



## A finite total-variation comparison

Run `python3 problems/honeycomb/verification/loop_distance.py` from the repository root. The same integer
trace bounds at 37 nodes yield the following comparisons for $H=4$ and
$N=18{,}830$, using total variation equal to half the sum of the absolute
probability discrepancies.

| Poisson parameter | Lower bound on TV | Upper bound on TV |
|---|---:|---:|
| 2 | 0.0000496481885273 | 0.0000496481885274 |
| Actual finite $\mathbb E W$ | 0.0000035022867750 | 0.0000035022867752 |

The first reference value is the round target for the transition. The
second uses the finite mean enclosed independently from a backward
difference. Neither comparison assumes convergence to a Poisson law.

Write $F(z)=\sum_i p_i z^i$, $m=36$, $h=2^{-20}$. For $0\le j\le m$
enclose the degree-$m$ truncation evaluated at $jh$ by subtracting
between zero and $(jh)^{m+1}$ from the interval for $F(jh)$. This bound
uses only nonnegativity and $\sum p_i=1$. In the variable $x=z/h$ interpolate
that truncated polynomial on the integers $0,\ldots,m$ with the usual
Lagrange basis

$$
L_j(x)=\frac{\prod_{0\le l\le m,\ l\ne j}(x-l)}
{(-1)^{m-j} j!(m-j)!}.
$$

For each $0\le i\le22$ multiply the node intervals by
$[x^i]L_j(x)/h^i$ and sum with directed endpoints. The resulting lower
bounds on $p_i$ give $\Pr(W\ge23)\le4.772\times10^{-17}$. This is a bound
on the actual count distribution.

For the comparison distribution, enclose $e^{-\mu}$ at the endpoints of
the parameter interval by the alternating Taylor polynomials through
degrees 81 and 80. The omitted terms decrease in magnitude for
$0\le\mu\le2$. Multiply by interval bounds for $\mu^i/i!$ to enclose
$q_i$. Finally sum $(p_i-q_i)_+$ through index 22. The missing positive
part lies between zero and $\Pr(W\ge23)$. This one-sided calculation
already gives total variation, with no additional factor of two.
