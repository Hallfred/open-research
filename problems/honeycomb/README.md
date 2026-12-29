# Honeycomb monomer–dimer entropy

The target is the limiting natural logarithm of the number of all
matchings per vertex with both activities one. See the [model and
proof](proof.md) and [intervals and verification coverage](results.md).

Run all commands below from the **repository root**.

## Signed single-row calculation

The [angular calculation](angular.md) uses odd and even periods at
horizontal width 156. The candidate width is $35985/10^{48}$ and both
endpoints agree at 43 rounded places. Run

```bash
python3 problems/honeycomb/angular.py
node problems/honeycomb/verification/check_angular.cjs
bash verify-angular.sh
```

The first two commands check the deductions from 126 stored records
in two ways. The third reproduces the 77 new records, using C++20,
unsigned 128-bit integers and about 192 MiB for the main arrays, then
runs five tests and the Python endpoint check. The skew and paired
scripts below reproduce the 49 earlier inputs.

## Skew pressure calculation

The [mixed-trace bound](skew.md) adds 36 horizontally shifted
seams to the paired calculation. The resulting candidate interval
has width $12140/10^{41}$ and agrees to 36 rounded places. Run

```bash
python3 problems/honeycomb/skew.py
node problems/honeycomb/verification/check_skew.cjs
bash verify-skew.sh
```

The first two checks replay the deductions from stored integers
using two different polynomial expansions. The last regenerates the
36 new records using C++20 (unsigned 128-bit integers, roughly
192 MiB for the three largest arrays combined) and runs the Python
tests. The 13 underlying straight records have their own producer
below. The basic `verify.sh` does not run either producer.

## Paired pressure calculation

The [paired proof](paired.md) gives the earlier local candidate, width
$25955/10^{38}$. Start with `python3 problems/honeycomb/paired.py` to
check the signed inequalities from the stored integer records. The full
`bash verify-paired.sh` regenerates the records through height 28
with GCC, C++20 and OpenMP and runs the Python tests. Allow several
minutes and roughly 1.3 GB of memory. The first trace is a two-row
ladder and the remaining thirteen use the same rotation witnesses as
the [earlier calculation](necklaces.md). For a second endpoint check,
run `node problems/honeycomb/verification/check_paired.cjs`.
The original verification
scripts retain their own reference files.

## Polynomial trace and portable certificate

For a self-contained proof and calculation, see the
[portable certificate](certified/README.md).
Run `python3 -I problems/honeycomb/certified/run.py` with just the
standard library. Its height-18/20 interval has width 7.223679 × 10⁻¹⁸.
Run `bash verify-certified.sh` for a replay, small examples and a
second check of both rounding cells using C++ and OpenMP.

The [polynomial trace proof](filtered/README.md)
and [Python program](filtered/run.py) give the earlier
local candidate, width 1.37651 × 10⁻³¹. Use Python 3.12 with NumPy 2.2.6
and run `python3 -I problems/honeycomb/filtered/run.py`. The separate
`bash verify-filtered.sh` checks all heights against the C++ quotient
and both endpoints by direct exponentiation. Set `FILTER_PYTHON` to
an absolute interpreter path if needed.

## When independent positions fail

The [proposed spatial threshold](spatial-threshold.md) has a direct
counterexample in Section 4. The threshold parameter is
$N\sqrt H\,\Delta_H^2$, where $\Delta_H$ is the pressure correction
per column. The proof uses [path survival beside a wall](wall-survival.md)
and a [comparison for two paths](soft-wall.md). To check the finite
steps run

```bash
python3 problems/honeycomb/verification/test_soft_wall.py
(cd problems/honeycomb && python3 -m unittest verification.test_wall_survival \
  verification.test_spatial_threshold)
```

The earlier results and their checks are below.

## Boundary memory

The [boundary response](boundary.md) relates the optimal rank-one error
of an open strip to winding on its double cover. Run
`python3 problems/honeycomb/verification/test_boundary.py` for small exact
checks, including unequal activities. Run
`python3 problems/honeycomb/boundary.py` for the 1% thresholds using
the stored [pressure calculation](necklaces.md). The same note gives
a proposed ratio limit for fixed positive horizontal and vertical
weights and its consequences for the singular values.

The [physical loop calculation](loop-counts.md) uses only Python 3.10+
and the standard library. To see the exact small counts and the finite
4 by 18,830 bounds, run from the root

```bash
python3 problems/honeycomb/verification/loop_counts.py
python3 problems/honeycomb/verification/crossover.py
python3 problems/honeycomb/verification/loop_distance.py
(cd problems/honeycomb && python3 -m unittest verification.test_loops)
```

The [spatial law](spatial.md) gives separate candidate estimates for
the number of winding loops and their positions. Reproduce the rational
bounds at heights 8 through 20 with
`python3 problems/honeycomb/verification/test_spatial.py`.

The [exclusion argument](exclusion.md) explains why the total count can
remain close to Poisson long after the positions become distinguishable.
It includes a finite bound and a separate calculation of two prescribed
zigzags. See the [open threshold question](../../discovery/candidates/winding.md).
Reproduce both calculations from the root with

```bash
python3 problems/honeycomb/verification/test_exclusion.py
python3 problems/honeycomb/verification/test_zigzags.py
```

The [directional bound](tilt.md) improves the estimates for graphs
remaining after a loop has been removed. Run
`python3 problems/honeycomb/verification/test_tilt.py` for its checks.

[All winding shapes at separation two](contact.md) gives bounds for
heights 4, 6 and 8. Run `python3 problems/honeycomb/verification/marked.py`
for heights 4 and 6. Add `--height 8 --exact` for the larger replay.

The [pair criterion](pair-criterion.md) and [distance calculation](pair-distance.md)
ask which features of that profile decide the whole spatial error.
Their auxiliary probability tests are included below.

The [two-path inequality](path-cap.md) and [pair rate](pair-rate.md)
give the exponential scale for that criterion. To replay the finite
inequality, run `python3 problems/honeycomb/verification/test_path_cap.py`.
The strip calculations at total widths through twelve are in Section 6
of the rate note.

Run the boundary and winding checks with

```bash
(cd problems/honeycomb && python3 -m unittest \
  verification.test_boundary verification.test_loops verification.test_spatial \
  verification.test_exclusion verification.test_zigzags verification.test_tilt \
  verification.test_marked verification.test_pair_distance \
  verification.test_pair_strips)
```

## The size of the cylinder correction

The [Gaussian tail](row-tail.md), [slab construction](slab-load.md)
and [horizontal run reversals](row-anticoncentration.md) give
$\Delta_H\asymp H^{-1/2}\tau^H$. Start with the
[local covariance theorem](row-local.md) for the scope, including the
spatial consequences. Check finite steps with

```bash
(cd problems/honeycomb && python3 -m unittest verification.test_row)
```

The tests cover constants, polynomial identities, the reflected join
and the positive expansion of path weights. The infinite-volume
estimates need mathematical review.

The [pair range bound](pair-chaining.md) estimates horizontal
excursions at any usable cut and yields $J_H/\rho_H^2=O(\sqrt H)$.
Run its five checks from the root with
`python3 problems/honeycomb/verification/test_pair_chaining.py`.

## Transfer calculations and rates

Run `bash verify-necklaces.sh` for the earlier winding calculation.
[Local deletion along winding cycles](paths.md)
and the [rotation calculation](necklaces.md) give
a width of 9.85 × 10⁻²⁸ using transfer heights through 28.
The full check took about 62 s locally with two OpenMP threads
and 1.16 GiB peak memory. It requires GCC with OpenMP support.
Run `bash verify-paths.sh` for a second implementation of the full
weighted sum using the stored height-28 ratios.

The [two-sided finite-height estimate](rate.md)
covers every even height from 28 onward. Check its rational constants
with `python3 problems/honeycomb/rate.py` without a transfer calculation.

The [proposed rate theorem](bridges.md) relates the
exponential decay of that error to vertical monomer correlations.
Run `bash verify-bridges.sh` for **0.133893 < τ < 0.13394938** using
reflection and [first arrivals](ascents.md).
Use `CHECK_CORRELATION=1 bash verify-bridges.sh` to repeat the three
correlation intervals and all 32,805 transition intervals with second
implementations.

Run `bash verify-cylinders.sh` for the previous direct calculation. The
[cylinder proof](cylinders.md) bounds the bulk entropy
directly from strips of heights 22 and 24. Two implementations check the
same integer certificate in about 55 s total with 516 MiB peak memory.

## Moment calculations

Run `bash verify.sh` for the separate moment programme. Linux or WSL with Bash, GCC
supporting C++20 and unsigned `__int128`, diff and Python 3.10+ suffices.
No packages or network are needed. The full default run took about 132 s
locally. It builds in a temporary directory and leaves references untouched.

- [Results and verification coverage](results.md) give the
  original and extended candidate enclosures and a second, slower check.
- [Model, proof and audit](proof.md) derive the limit,
  enumeration, extremal bounds and rounding.
- [Higher moments and spectral bounds](extension.md)
  cover the order-48 calculation and the finite-memory approximation.
- [Inverse activities](inverse.md) derive the smaller
  rectangle cutoff and the order-58 moment computation. [Cycle states](cycles.md)
  give the spectral certificate for that enclosure.
- [Literature](literature.md) separates the published
  benchmark from numerical estimates and open priority questions.
- [Research log and hypotheses](research-log.md) and
  [roadmap](../../docs/roadmap.md) describe what to try next.
- The [maintenance audit](audit-report.md) records
  documentation, arithmetic and implementation cross-checks.

## Quick replays with stored data

For rational bounds trusting stored ratios, run
`python3 problems/honeycomb/winding_paths.py` for the winding result,
`python3 problems/honeycomb/winding.py`, `python3 problems/honeycomb/necklaces.py` or the earlier
`python3 problems/honeycomb/cylinders.py`. For a quick replay trusting stored moments, use
`python3 problems/honeycomb/run.py` for the original candidate,
`python3 problems/honeycomb/radau.py` for the comparison through order 42,
`python3 problems/honeycomb/extended.py` through order 48, or
`python3 problems/honeycomb/high_order.py` for the current order-58
candidate and spectral bounds.

## Status

These are local computations with accompanying arguments. The portable
package passed the catalogue's local format and computation checks.
The [research log](research-log.md) records the polynomial trace
submission. External acceptance and priority remain open.
