# Contact probability for all proper shapes

**Candidate calculation · 29 December 2026.** The finite counts use only the
standard library. The error analysis uses the vacancy recursion and rooted
cycle tail from [spatial.md](spatial.md) and the geometric separation from [exclusion.md](exclusion.md).

Use the same unit-weight torus of even height $H$ and even width $N$ with $N\ge100H$. Let p be the probability of a mark at 0 and b the probability of
marks at both 0 and d, where d is fixed, positive and below D. These are
events of presence, without multiplicity. Mark a cycle hitting every column
at zero. The calculations also give the same bounds for any deterministic
choice of mark for those exceptional loops.

## Exact finite transfer

Take a slab with columns from -B through D+B-1, periodic height and free
horizontal ends. Mark one or two distinguished simple cycles in an ordered
pair of matchings. The cycles have odd vertical winding and are entirely
contained between columns 0 and D-1, with minima fixed at 0 and, for the
second label, d. Exclusion implies there is at most one such cycle per
specified minimum. For a fixed set of j distinguished loops the number of
ordered pairs containing them is 2^j times the square of the single-layer
matching count after removing their vertices. This permits any other loops
to occur spontaneously. The labels specify the two target positions, so
there is no permutation factor.

The frontier consists of one symbol per row. An ordinary symbol in {0,1,2,3}
specifies which of two independent residual matchings occupy a cut edge.
Every other symbol denotes a distinguished strand. Its sign identifies the
label. Its absolute value minus four is the row of the other endpoint of
its already processed path. Each label also stores a parity bit, counting
the number of vertical seam edges taken by that label modulo two, and a
bit recording closure. No per-path parities are needed since only one loop
is ever permitted for a label.

At each vertical bond, its two rows form a local update.

- Two ordinary rows can propagate any outgoing pair of masks disjoint
  from their respective incoming masks. Each residual layer with neither
  endpoint occupied on either side independently allows the vertical edge.
  If both inputs are empty one may instead start a distinguished path
  through the bond, emitting two paired strands of one active label.
- With one arriving strand, let it run straight or use the bond to switch
  to the other row. A switch requires the other input to be empty. The
  bilateral pairing is updated. For straight propagation the other row
  remains free for ordinary disjoint horizontal occupations.
- Two arriving strands may both run straight. With equal labels they may
  instead use the bond to concatenate their paths. If the ends already
  belong to one path, permit closure only for odd accumulated parity and
  when no further path of that label survives. Multiply by two at closure
  for the alternating matching colours. Closure freezes the label.

Taking a vertical seam bond toggles the corresponding label parity.
These operations implement all degree-two choices for each distinguished
vertex and reserve it from both residual matchings. A label cannot be
used before its designated starting column. At the end of that column,
at least one strand must be present since a single vertical pair cannot
form a loop. Local path starts remain possible later because a connected
cycle need not intersect a growing strip in a connected set. Multiple
closed components of a single distinguished label are disallowed.

Single-layer free strip transfers on the left and right are products
of the ordinary 4 by 4 matrices from [exclusion.md, §6](exclusion.md). The left
buffer supplies initial weights for two matching masks. Once all required
labels close, sum the two residual layers by their independent suffix
vectors. Reject histories with unclosed labels at the end of column D-1.
Divide by the full slab partition function squared to obtain exact
probabilities s and c for one and both starts.

## Uniform control of the errors

Require D+2B < 100H and q=8HD times 2^(-B) < 1. For any fixed distinguished
loop set, the quotient Z(G-C)/Z(G) is a product of at most HD successive
vacancy ratios. At each deletion, corresponding balls of radius B in the
slab and torus agree, including preceding deletions. The message
phi(x)=log(x/(2-x))/2 has oscillation log(7)/2 < 1 for x in [1/4,1].
The sum of absolute message derivatives is at most one at the root and
at most one half thereafter. Also |d log x / d phi|=2-x <= 2.
Thus log ratios differ by at most 4 times 2^(-B) each. Squaring and
summing positive weights, both truncated probabilities change by factors
between 1-q and 1/(1-q).

A proper odd loop starting at i in {0,d} but extending beyond the slab's
central D columns must travel at least D-i horizontal steps in each
direction on its lift, in addition to H vertical steps. Its probability
is bounded by t_i=8H times 2^(-H-2(D-i)) after summing the rooted cycle
tail over the H vertices in its starting column. This argument still
holds after deleting any fixed other cycle. Let P=s/(1-q)+t_0.
By translation with a row shift, P bounds any proper mark probability.
For the omitted pair events, condition on the precise other cycle. Its
removal leaves two independent uniform matchings. Thus a union bound
costs P(t_0+t_d), significantly less than t_0+t_d alone.
Finally the full-projection exception has probability at most
e=800 H^2 times 2^(-100H), uniformly over N at least 100H.

Consequently

    (1-q)s <= p <= P+e,
    (1-q)c <= b <= c/(1-q) + P(t_0+t_d) + e.

For the proper marks alone, both marginal probabilities equal $p$ if we ignore the exceptional full projections throughout. The interval here also covers the marginal at each individual site after including full projections, even when the tie rule breaks translation symmetry. Pairing opposite endpoints bounds the ratio

$
g_d=\frac{\Pr(\Xi_0>0,\ \Xi_d>0)}
{\Pr(\Xi_0>0)\Pr(\Xi_d>0)}.
$

This tests presence at two positions. The numerator is a sum over pairs of geometric shapes. It need not have the same relative enhancement as the two fixed zigzags in [the contact calculation](exclusion.md).

## Validation and findings

The test script enumerates every simple odd loop geometrically on small
open cylinders, with ordered endpoints canonicalized as in test_exclusion.
It independently computes residual counts by vertex deletion, with zero,
one or two buffer columns. Checks include neighboring starts, odd and
even offsets, heights 4 and 6, and two tolerances at height 4.
A separate consistency check at D=26, B=60 yielded
18830 s = 1.9998165515973512 at height four, consistent with the
full-torus calculation in [loop-counts.md](loop-counts.md).

From the root, run the first command for heights four and six (D=24, B=60). The second runs the two larger transfers at D=20, B=50.

```bash
python3 problems/honeycomb/verification/marked.py
python3 problems/honeycomb/verification/marked.py --height 8 --exact
python3 problems/honeycomb/verification/test_marked.py
```

The height-eight run reproduces the two raw fractions in [marked-8.txt](marked-8.txt). The quick test reads those fractions only to check conversion and the error budget. It separately compares the transfer with vertex deletion on smaller graphs. The height-eight calculation takes a few minutes and
used roughly 520 MB at sampled times on the original machine. Add
`--exact` for the unrounded slab fractions, and `--verbose` to see the
number of states and partial sums per column. Height eight reached
305,564 and 478,964 active states at full column boundaries for the
single- and double-label calculations.

| H | joint probability / product of marginals |
|---:|---:|
| 4 | [2.1172575726, 2.1172575741] |
| 6 | [1.8464219158, 1.8464219516] |
| 8 | [1.58978126, 1.58997310] |

For separation two the all-shape ratio is above one at every tested height. It decreases across these three heights. The fixed-zigzag table uses a different comparator, namely the same two shapes separated by twelve on a 24-column torus. A trend in three heights does not establish a limit.

Exploratory central slab ratios at D=26, B=60, without torus error bars,
give the following profile. To reproduce each entry, evaluate `slab(h,26,60,d)/slab(h,26,60)**2` from [marked.py](verification/marked.py) before rounding.

| H | d=2 | 3 | 4 | 5 | 6 | 7 |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 2.117258 | 1.289639 | 1.006934 | 1.013514 | 0.999176 | 1.000404 |
| 6 | 1.846422 | 1.468654 | 1.128354 | 1.024410 | 1.005058 | 1.000634 |

The truncated sum of g_d-1 over 2<=d<=13 for these ratios is about 1.427
and 1.474 respectively. For proper mark indicators, the normalized
variance correction on an even torus is exactly
p[-3 + 2 sum_{d=2}^{N/2-1}(g_d-1) + (g_{N/2}-1)], where p and g are the
true proper-mark probability and pair ratios. This motivates studying
the whole profile and its absolute sum. Even tight second-order control
would leave higher-order dependencies unresolved.
