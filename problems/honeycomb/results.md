# Honeycomb entropy results · 2026-12-18

All entropy intervals are closed with exact terminating decimal endpoints.
K counts moments of x = z² through order K, including M_0 = 1, so the
largest adjacency power is 2K. The target is dimensionless entropy per
honeycomb vertex in natural-log units at both activities one.

## Odd and even periods · 2026-12-29

The [signed single-row calculation](angular.md) gives the following candidate interval for the same per-vertex entropy.

$$
 0.581700366379569565962363075913424612274258452542
 \le h \le
 0.581700366379569565962363075913424612274258488527.
$$

Its width $35985/10^{48}=3.5985\times10^{-44}$ is about **3.37 million times narrower** than the skew interval. Both endpoints round to **0.5817003663795695659623630759134246122742585** at 43 decimal places. The [Python](angular.py) and [Node.js](verification/check_angular.cjs) calculations give the same endpoints. They share the 126 input records and the trial coefficients. The 77 new witnesses use at most 22 rows. This is a local result. See the [pending proposals](literature.md#pending-proposals--2026-12-18) before interpreting its precision.

## Mixed traces · 2026-12-29

The [skew-seam proof](skew.md) and [rational replay](skew.py) give this candidate interval for entropy per vertex at unit activity.

$$
 0.58170036637956956596236307591342461218706
 \le h \le
 0.58170036637956956596236307591342461230846 .
$$

The width $12140/10^{41}=1.2140\times10^{-37}$ is about **2,138 times narrower** than the paired interval. Both endpoints round to **0.581700366379569565962363075913424612** at 36 decimal places. The calculation reuses the straight moments and adds 36 skew periods of height at most 22. A separate [Node.js calculation](verification/check_skew.cjs) expands the trial polynomials in a Laurent variable and obtains the same endpoints. Neither a closed form nor a priority claim follows.

## Paired pressure witnesses · 2026-12-29

For the original free-boundary entropy the new [candidate proof](paired.md)
and [rational verification](paired.py) give

    0.58170036637956956596236307591342446927 ≤ h
                                         ≤ 0.58170036637956956596236307591342472882.

The width $25955/10^{38}$ is about **530.34 times narrower** than
the earlier [degree-13 interval](filtered/README.md). Both endpoints
round to **0.58170036637956956596236307591342** at 32 places.
The proof uses the row trace at width 128, the ladder and thirteen
column witnesses through height 28. It does not depend on the proposed
winding statistics.

This is a local interval with a reproducible argument. Other
[pending proposals](literature.md#pending-proposals--2026-12-18)
claim higher precision. Exact evaluation, human review, priority
and external acceptance are separate issues.

## Threshold for independent positions · 2026-12-29

The [proposed answer](spatial-threshold.md) to the [spatial question](../../discovery/candidates/winding.md)
is negative. At unit activity, for even $H\to\infty$, even $N\ge100H$,
$$
 J_H\asymp\sqrt H\,\rho_H^2,\qquad
 D\to0\ \Longleftrightarrow\ D_*\to0\
 \Longleftrightarrow\ N\sqrt H\,\Delta_H^2\to0 .
$$
Divergence of the last parameter gives $D_*\to1$. Here $D$ uses
independent Poisson counts of mean $2\Delta_H$ per column and $D_*$
allows unequal deterministic intensities. At the even width nearest
$H^{3/4}\tau^{-2H}$, two occupied columns within $H^{1/3}$ of one
another are overwhelmingly likely in the homogeneous comparison and
vanishingly likely in the actual overlay. Yet $N\Delta_H^2\to0$.

The proof uses [control of the entire range](pair-chaining.md),
[wall survival](wall-survival.md) and [a weighted wall comparison](soft-wall.md).
It predicts $g_d\to0$ at every fixed positive distance, despite the
first few exact ratios above one at distance two. The statement
concerns a joint limit and supplies no practical crossover height.
The [earlier results](#physical-winding-counts--2026-12-29) at
fixed height and the scalar Poisson estimates remain separate.

## Open strip at 1% relative error · 2026-12-29

The [boundary calculation](boundary.md) concerns the full table of
open-end counts. At unit weights a rank-one fit at depth four meets
1% relative Frobenius error for all even widths from 1000 through
8362, and fails for all even widths from 8364 onward. These are
finite inequalities using the stored cylinder brackets. The proposed
ratio and spectral limits in that note are separate. The per-vertex
entropy benchmark is unchanged.

## Physical winding counts · 2026-12-29

On the unit-weight 4 by 18,830 torus the [finite count calculation](loop-counts.md)
encloses the expected number of odd vertical winding loops between
1.999816551597 and 1.999816551598. The proposed total variation enclosure
against Poisson(2) is [0.0000496481885273, 0.0000496481885274].
Using the actual finite mean gives [0.0000035022867750, 0.0000035022867752].
These are local arithmetic replays under the transfer argument. Fixing the
height cannot prove a joint limit.

## A directional estimate on deleted lattices · 2026-12-29

The [tilted path argument](tilt.md) gives a proposed bound
$4(3-2\sqrt2)^H$ for the probability a given site lies on a vertically
winding cycle at unit activities, even on any remaining subgraph. The
resulting scalar TV bound is $144H(3-2\sqrt2)^H$. At height 16 this
is below $1.31\cdot10^{-9}$, including the large width in the separation
example. The earlier estimates below remain valid independently of
this refinement. The argument also gives a weighted bound on the
second eigenvalue without numerical pressure data.

## Spatial distribution · 2026-12-29

[Candidate proof and finite error budgets](spatial.md). At unit activities
and even periods of at least four, the proposed total variation error
for the loop count versus a Poisson variable with its true mean is at
most $337H4^{-H}$ uniformly in width. The same bound controls the relative
difference of variance from mean. A separate estimate for the entire
vector of marked columns uses means $2\Delta_H$ and costs at most
$4100H4^{-H}N\Delta_H$ when $H\ge8$ and $N\ge100H$.

At height 16 and the example width in §6 the latter bound, including
adjustment to total mean two, is below 16 parts per million. This
prediction depends on the proposed proof. The test checks the rational
error budget without simulating the torus. No priority claim.

## Where independent positions fail · 2026-12-29

[Candidate separation](exclusion.md). At height 16 and width $10^{31}$
the computed upper bound on scalar TV against Poisson with the true
mean is below $1.26\cdot10^{-6}$. The proposed lower bound on the
spatial TV against **every** product of Poisson variables exceeds
$1-10^{-11}$. These are deductions from pressure brackets and analytic
estimates, with no enumeration at that width.

For two specified straight zigzags on the 12 by 24 torus, separation
two is about 144.34 times as likely as separation twelve. The exact
finite comparison leaves open the [effect of other shapes](../../discovery/candidates/winding.md).

## Contact probability across all shapes · 2026-12-29

[Finite slab calculations with torus error bounds](contact.md).
For two occupied columns separated by two, the ratio of the joint
probability to the product of the marginal probabilities lies in the
following candidate intervals uniformly in even widths $N\ge100H$.

| Height | Lower | Upper |
|---:|---:|---:|
| 4 | 2.1172575726 | 2.1172575741 |
| 6 | 1.8464219158 | 1.8464219516 |
| 8 | 1.58978126 | 1.58997310 |

These compare presence events after summing over loop shapes.
The increasing ratios for **prescribed** zigzags at width 24 use a
different observable and a different reference separation. A single
separation cannot decide the spatial threshold.

## Spatial threshold reduced to two-point data · 2026-12-29

A [candidate criterion](pair-criterion.md) reduces vanishing spatial
total variation to $NJ_H\to0$, with $J_H$ a sum of pair discrepancies
on one torus of width $256H$. A [stronger proposal](pair-distance.md)
expresses the distance up to a vanishing absolute error by comparing
two Poisson vectors of pair counts. Both allow the comparator to
optimize each column mean. They require the earlier spatial estimates.

The [original problem](../../discovery/candidates/winding.md) remains
undecided. It is now enough, subject to the proofs, to determine if
$J_H/\rho^2$ is bounded in height, where $\rho$ is the chance of a
short-cycle mark at a fixed reference column. A decreasing trend at
one distance cannot decide the sum.

## Exponential rate of nearby pairs · 2026-12-29

The [two-path inequality](path-cap.md) gives a Euclidean distance
between targets in a finite bipartite graph, after normalizing by
single-path sums. The [winding application](pair-rate.md) proposes
$\lim p_{H,d_H}^{1/H}=\lim J_H^{1/H}=\tau^2$ whenever
$2\le d_H=o(H)$, and $\sum_{d=1}^{40H}p_{H,d}=O(H\tau^{2H})$.
Together with the criterion this puts the change in spatial Poisson
behaviour at width base $\tau^{-2}$, leaving factors of polynomial
and smaller order to be determined. The proof uses the full sum
over short shapes. The finite-width strip estimates in Section 6
are auxiliary checks and go through total width twelve.

## The order of the cylinder correction · 2026-12-29

The new candidate is a two-sided estimate with constants independent
of even $H$. At unit activities and reference width $256H$,
$$
 \Delta_H\asymp \rho_H\asymp H^{-1/2}\tau^H,\qquad
 1\le J_H/\rho_H^2\le CH .
$$
Here $\Delta_H$ is log pressure per column in excess of $H$ times
the bulk entropy. This identifies a power of the height. It leaves
the limit of $\sqrt H\,\Delta_H/\tau^H$ open.

The [row-tail proof](row-tail.md) and [bounded-load slabs](slab-load.md)
give the lower bound. Reversing [horizontal runs](row-anticoncentration.md)
gives the upper bound. The [local theorem](row-local.md) also proposes
two-sided bounds for absolute plane monomer covariance at row distance
$n\ge1$ and horizontal displacement $x$. Its order is
$\tau^n/\sqrt n$ for $|x|=O(\sqrt n)$, with upper and lower factors
of the form $\exp(-c\min(x^2/n,|x|))$ at all displacements. The two
constants in the exponents can differ. This is not a limiting density.

## Horizontal ranges and the pair sum · 2026-12-29

The [chaining argument](pair-chaining.md) sharpens the linear upper
bound to $\sum_{d\le40H}|g_d-1|=O(\sqrt H)$, hence
$J_H/\rho_H^2=O(\sqrt H)$. Here $g_d=p_{H,d}/\rho_H^2$.
At a fixed starting gap the proof uses an unnormalized measure on
disjoint paths. The range divided by $\sqrt H$ has an exponential
tail in that measure, uniformly in the gap.

## Polynomial trace tests at heights 4 through 26

The [proof](filtered/README.md), [program](filtered/run.py) and
[claim](filtered/claim.json) give

    0.581700366379569565962363075913325965 ≤ h ≤ 0.581700366379569565962363075913463616.

The width is **137651/10^36**, over 7155 times narrower than the
earlier local winding interval. Both ends round to
**0.581700366379569565962363075913** at 30 places. Several
[pending proposals](literature.md#pending-proposals--2026-12-18)
claim much tighter intervals. This approach uses ordinary power sums
of a finite row matrix with no imported boundary data. The upstream
format and offline computation checks passed locally. Independent
review and acceptance remain separate.

## Local deletion at height 28

The [path calculation](paths.md) gives the local candidate

    0.581700366379569565962363075145 ≤ h ≤ 0.581700366379569565962363076130.

The width is **985/10^30**, about 18.06 times narrower than the
preceding 17790/10^30. Both endpoints round to
**0.58170036637956956596236308** at 26 places.
The calculation still uses only the height-28 pressure in its final
bound. It refines the probability of winding in the double cover.

Run `bash verify-necklaces.sh` to recompute the pressures, the
[weighted interval](expected-paths.txt) and the checks described
below. The total was about 62 s and 1.16 GiB peak locally.
`python3 problems/honeycomb/winding_paths.py` trusts the stored ratios.
The [tests](verification/test_winding_paths.py) check the main steps
separately. The [second implementation](verification/path_audit.py)
matched both rational winding probabilities before rounding. Run
`bash verify-paths.sh` using the stored ratios (37 s and 223 MiB locally).
Independent review remains open.

## All even heights H ≥ 28

Let b_H = binom(H,H/2)/2^H. The [uniform argument](rate.md) proposes

    0.38 b_H (0.1108)^H ≤ p_H − Hh ≤ 0.51 b_H (0.15353)^H,

where p_H is the log count per column. This gives a strictly positive
lower bound and improves the earlier 2/4^H upper bound. It does not
identify a unique exponential rate. The [constants](rate.py) can be
checked without the pressure data. At H=28 the direct path calculation
above is tighter.

## Exponential rate and correlations

The [proposed rate theorem](bridges.md) identifies the limit of
(p_H − Hh)^(1/H) along even H with the exponential base τ of the
absolute vertical monomer covariance, both at fixed column and summed
over a row. Reflection with three [integer intervals](expected-correlation.txt)
gives τ > 0.133893. A [first-arrival calculation](ascents.md) bounds the
row sum's lower and upper exponential rates strictly between 0.13388496
and 0.13394938, without requiring the cylinder argument. Together,

    0.133893 < τ < 0.13394938.

This narrows the original range [0.1108, 0.15353] by a factor above
750. The finite-H inequalities above retain their original constants.
No prefactor or exact value follows.

Run `bash verify-bridges.sh` for the uniform constants, correlation and
transition calculations, componentwise inequalities and small tests.
Add `CHECK_CORRELATION=1` for Python reconstructions of both C++ tables.
Both implementations use the same truncation arguments. The proposed
proofs need independent mathematical review.

## Portable bound at heights 18 and 20

The [standalone proof](certified/README.md), [program](certified/run.py)
and [claim](certified/claim.json) give the local candidate

    0.581700366379569558751156 ≤ h ≤ 0.581700366379569565974835.

The width is **7223679/10^24**, over 431 million times narrower than
the quoted ACH interval. Both endpoints round to **0.5817003663795696**
at 16 places. This version trades precision for a short proof and
replay. It counts two columns at a time with arbitrary-precision integers,
including the seam explicitly. Trace inequalities avoid any assumption
on convergence of power iteration. Neither the high moments nor the
later winding and rate arguments enter the proof.

Run `python3 -I problems/honeycomb/certified/run.py` from the repository
root. The three files passed the [catalogue checks](literature.md#portable-certificate--2026-12-18)
locally with a placeholder login. The upstream runner took 48 s and
259540 KiB peak on CPython 3.12.16 in its network-isolated `unshare`
mode with one CPU and a 2 GB address-space limit. Docker was unavailable.
The printed fractions equal the decimal claim exactly. The mathematical
proof still needs independent review.

`bash verify-certified.sh` runs a separate Linux check with the Python
interpreter selected by `CERT_PYTHON` (default `python3`), coreutils,
util-linux and GCC with OpenMP. It copies just the program into a fresh
directory and limits CPU affinity, memory and time. This local script
does not itself isolate networking. The [tests](verification/test_certified.py)
check the four catalogue boxes, all basis vectors at heights four and
six, torus traces and ratio extrema. They also regenerate the rotation
quotient at both production heights and use exponential series bounds
to check both adjacent grid points for each endpoint. The computations
share the row trace theorem.

## Earlier winding correction at height 28

The [finite double-cover argument](winding.md) gives the local candidate

    0.581700366379569565962363058945 ≤ h ≤ 0.581700366379569565962363076735.

The width is **17790/10^30**, about 11.76 times narrower than the
previous 209149/10^30. Both endpoints round to
**0.5817003663795695659623631** at 25 places. The upper endpoint
decreased by two units at 30 places. Most of the gain comes from
raising the lower endpoint.

Run `bash verify-necklaces.sh` for the transfer and the [winding
tests](verification/test_winding.py), or `python3 problems/honeycomb/winding.py`
to trust the stored ratios and recompute the [new interval](expected-winding.txt).
The doubled torus enters through a probability identity. No larger
transfer or extra matching moments were computed. The proof and
implementation have been checked locally and await independent review.

## Rotation classes and exponential error bound

| Measured heights | Bound | Lower | Upper |
|---|---|---:|---:|
| 22, 24 | With error bound at 36 | 0.581700366379569565961655181874 | 0.581700366379569565962366123382 |
| 24, 26 | With error bound at 38 | 0.581700366379569565962351063064 | 0.581700366379569565962363124377 |
| 26, 28 | Direct | 0.581700366379569565962362456769 | 0.581700366379569565962363076737 |
| **26, 28** | **With error bound at 42** | **0.581700366379569565962362867588** | **0.581700366379569565962363076737** |

The [rotation argument](necklaces.md) reduces the previous 22,24 width
by a factor of about 10,036 to **209149/10^30**. Both endpoints round
to **0.581700366379569565962363** at 24 places. The direct result uses
only transfer matrices. The stronger lower bound also uses the path-tree
identity and a polynomial tail estimate. Neither uses enumerated moments.
The largest computed height is 28. The bound at 42 follows analytically.

Run `bash verify-necklaces.sh` to recompute the [ratios](necklace-ratios.txt)
and check the [endpoints](expected-necklaces.txt). This took about 47 s
and 1.16 GiB peak locally. The [quick calculation](necklaces.py) trusts
the stored ratios. The implementation checks and the proof await independent
review. The results give no separate verification of moments 49–58.

## Earlier direct cylinder bounds

| Heights | Lower | Upper |
|---|---:|---:|
| 8, 10 | 0.581700360495647656257613 | 0.581700366398702581629692 |
| 10, 12 | 0.581700366285467678146531 | 0.581700366379830097715832 |
| 20, 22 | 0.581700366379569565839781 | 0.581700366379569565962557 |
| **22, 24** | **0.581700366379569565960268** | **0.581700366379569565962367** |

The [cylinder argument](cylinders.md) uses counts of all matchings at
unit activity directly. Heights 10 and 12 improve both quoted ACH
endpoints and reduce the width by a factor of 33.06. Heights 22 and 24
give width **2099/10^24**, strictly inside the best order-58 interval
and 17.64 times narrower. Both endpoints round to
**0.58170036637956956596** at 20 places. This provides an independent
route to the observable. Individual high moments still need checking.

Run `bash verify-cylinders.sh` from the repository root. Two integer
implementations check the [component ratios](cylinder-ratios.txt).
The [rational replay](cylinders.py) and exponential tests check the
[endpoints](expected-cylinders.txt). The total was about 55 s and
516 MiB peak locally. No moments enter this script. The separate
`python3 problems/honeycomb/cylinders.py` trusts the stored ratios.

## Moment bounds

| Evidence | K | Lower | Upper |
|---|---:|---:|---:|
| [ACH hex row](literature.md), quoted rigorous interval | 24 | 0.58170036482 | 0.58170036794 |
| Local Radau calculation using only ACH data | 24 | 0.58170036533245536099 | 0.58170036753423955054 |
| Original local Hermite candidate | 28 | 0.581700366325667 | 0.581700366439874 |
| Local Radau comparison | 28 | 0.58170036632566729606 | 0.58170036643987306099 |
| Prior local candidate with support [0,8] | 42 | 0.58170036637956762867 | 0.58170036637957172886 |
| Radau with support [0,7.78] | 42 | 0.58170036637956762867 | 0.58170036637957153690 |
| Radau with support [0,8] | 48 | 0.58170036637956954093 | 0.58170036637956959396 |
| Prior local candidate with support [0,7.78] | 48 | 0.58170036637956954093 | 0.58170036637956959149 |
| Radau with support [0,8] | 58 | 0.581700366379569565943972 | 0.581700366379569565982950 |
| **Best moment candidate with support [0,7.774]** | **58** | **0.581700366379569565943972** | **0.581700366379569565980995** |

The best moment width is exactly 37023/10^24, about 1,366 times smaller
than the previous 5056/10^20. Both order-58 intervals round to
**0.581700366379569566** at 18 places. The printed numerical estimate
of [Li, Liu and Wang](literature.md) lies below the interval, within
their quoted uncertainty.

The [base proof](proof.md) shows that Radau rules attain both extremes
over measures with the given moments and support. Rounding adds less
than two units in the last printed place to each Radau spread. The
[order-48 extension](extension.md) gives the first finite-memory bound.
The [inverse activity argument](inverse.md) reduces the required
rectangle side sum from K+2 to ⌊K/2⌋+2 and checks all earlier moments
via different series. The [cycle calculation](cycles.md) gives candidate
bounds **7.757649 < ρ² ≤ 7.774** for the squared adjacency norm of the
self-avoiding path tree. The memory-24 relaxation has the separate
lower bound 7.772 < ρ(T_24)². At order
58 replacing support [0,8] by [0,7.774] reduces the width by about 5%.

## Moment evidence and reproduction

From the repository root, run `bash verify.sh`. The existing CI job runs
the same command. The default checks cover the following calculations.

1. The original [walk count](moments.cpp) through K = 28, compared with
   [moments.txt](moments.txt), and [run.py](run.py) against
   [expected.json](expected.json), including its published prefix check.
2. A fresh [finite-box expansion](verification/rectangles.cpp) at K = 42,
   compared entry by entry with the original data plus
   [the 14 additional integers](moments-29-42.txt). It also checks counts
   2, 18, 148 and 2679 on 1×2, 2×3, 2×5 and 4×4 in both sweep directions.
3. [Exact quadrature](radau.py) against [separate references](expected-radau.txt)
   for K = 24, 28 and 42. [Direct Hermite integration](verification/hermite.py)
   checks the original and extended rounding independently of that solve.
4. [Python strip expansion](verification/packed.py) through K = 28 and
   [small cases](verification/test_audit.py) including edge-subset counts,
   both phases, a known three-atom measure and invalid inputs.
5. A [symmetry-reduced walk count](verification/symmetric_walks.cpp)
   through K = 32 and a [cached walk count](verification/cached_walks.cpp)
   through K = 36. Run `WALK_ORDER=42 bash verify.sh` for the full check.
6. [Strip enumeration](verification/strips.cpp) through K=48 modulo 2^64,
   followed by [unique lifting](verification/lift.py) and comparison with
   the regenerated prefix and [six further integers](moments-43-48.txt).
7. [Spectral inequalities](support.py), the [new replay](extended.py)
   against [its own reference](expected-extended.txt), and direct
   Hermite checks of all three distinct K=48 endpoints before rounding.
8. [Finite inverse marginals](verification/inverse.cpp) and
   [series reversion](verification/revert.py) through K=58. These reproduce
   every entry through K=48 and the [last ten moments](moments-49-58.txt).
   [Additional tests](verification/test_inverse.py) check the single hexagon,
   a tree, the lifting bound and agreement of the two memory constructions.
9. [Compressed state inequalities](cycles.py), [order-58 replay](high_order.py)
   against [the new reference](expected-58.txt), and independent direct
   Hermite checks of all three distinct K=58 rounding bins.

For the full Python box check run
`python3 problems/honeycomb/verification/packed.py 42` (about 97 s locally).
It agreed on all 43 integers. The two box implementations share the
connected-support argument. The cached walk enumeration agreed through
K=42 in a separate run (92 s for the count), independent of both box
expansions. Both endpoint implementations share the matching-measure identity and interpolation sign theorem.

The integers M_29 through M_42 came from compiling `verification/rectangles.cpp`
with `g++ -O3 -std=c++20 -DORDER=42` and retaining lines 30–43 after
checking the prefix. SHA-256 of the extension is
`88890ec49f4ff952ef4dd6f0c421342e979e7160e8bb76adaa1352d00c87a0c1`.
M_43 through M_48 came from the last six lines of the order-48 strip
calculation after lifting and checking the entire prefix. SHA-256 is
`a7e7e0cec8f9c5ce7e666ae26b5f652b106045dee4f67b4c877371561dfa6aef`.
A separate build of the original rectangle enumeration matched all 49
residues (74 s for the count). Use `CHECK_RECTANGLES=1 bash verify.sh`
to include that comparison. The inverse calculation now checks orders
43–48 without the log-derivative cutoff or the four-diagonal formula.
It shares the finite graph, bounding-box translations and general idea
of recovering integers from small polynomial integrals.

The last ten integers came from the last ten lines of the inverse
calculation at K=58 after verifying the first 49 entries. SHA-256 of
`moments-49-58.txt` is
`576418a144745508dcbce25e56dfbe02aecef864bd156e848e289c7301d81c69`.
Computing both phases directly and using reflection where possible
gave identical finite series. All three edge directions agreed.
**Orders 49–58 have one underlying enumeration method.** Walk replication
stops at 42 and the original log-derivative calculation at 48.

References are regression fixtures. Correctness rests on the derivations
and implementations. All local results remain candidates for independent
review. No exact value, external acceptance, submission or novelty is claimed.
