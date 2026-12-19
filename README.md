# Open research

This workspace keeps each problem's mathematics, code, evidence and open
questions together. The first programme studies the **honeycomb monomer–dimer
entropy**, the limiting natural log of the count of all matchings per vertex
with both activities one.

## EV scheduling

The [EV project](problems/ev/README.md) asks how many future hourly
commands a charging fleet must see to realize every feasible aggregate
schedule. The [candidate proof](problems/ev/proof.md) reduces this to
pairs of cars when all are connected from the start. The
[variable notice result](problems/ev/notice.md) gives the latest time
to announce each command and the finest feasible announcement blocks.
The [inverse problem](problems/ev/inverse.md) asks which calendars arise
and how few cars can require them. See the [proof audit](problems/ev/proof-audit.md)
and [structural exploration](problems/ev/structure.md) for background.
The [review draft](problems/ev/notice-paper.typ) gives a standalone
argument for the notice theorem, including [integer rates, supply limits
and adaptive requests](problems/ev/extensions.md). See [how to build the PDF](problems/ev/README.md#review-draft).
Run `bash verify-ev.sh` for the game, dispatcher and witness checks.
Use `CHECK_FOUR_COVER=1 bash verify-ev.sh` with libisl for the
[computer-assisted four-entry bound](problems/ev/four.md).
Run `CHECK_FOUR_SMT=1 bash verify-ev.sh` with Z3 for a
[second arithmetic replay](problems/ev/four-smt.md).
The [five-entry exchange](problems/ev/exchange.md) gives a proposed
sharp maximum of nine cars. The [lower-bound family](problems/ev/five.md)
requires q+4 cars for every q ≥ 5.
See the [research survey](discovery/README.md) for the original motivation.

## Reproduce the honeycomb calculations locally

For a self-contained proof and calculation, see the
[portable certificate](problems/honeycomb/certified/README.md).
Run `python3 -I problems/honeycomb/certified/run.py` with just the
standard library. Its height-18/20 interval has width 7.223679 × 10⁻¹⁸.
Run `bash verify-certified.sh` for a replay, small examples and a
second check of both rounding cells using C++ and OpenMP.

The [polynomial trace proof](problems/honeycomb/filtered/README.md)
and [Python program](problems/honeycomb/filtered/run.py) give the tightest
local candidate, width 1.37651 × 10⁻³¹. Use Python 3.12 with NumPy 2.2.6
and run `python3 -I problems/honeycomb/filtered/run.py`. The separate
`bash verify-filtered.sh` checks all heights against the C++ quotient
and both endpoints by direct exponentiation. Set `FILTER_PYTHON` to
an absolute interpreter path if needed.

Run `bash verify-necklaces.sh` for the earlier winding calculation.
[Local deletion along winding cycles](problems/honeycomb/paths.md)
and the [rotation calculation](problems/honeycomb/necklaces.md) give
a width of 9.85 × 10⁻²⁸ using transfer heights through 28.
The full check took about 62 s locally with two OpenMP threads
and 1.16 GiB peak memory. It requires GCC with OpenMP support.
Run `bash verify-paths.sh` for a second implementation of the full
weighted sum using the stored height-28 ratios.

The [two-sided finite-height estimate](problems/honeycomb/rate.md)
covers every even height from 28 onward. Check its rational constants
with `python3 problems/honeycomb/rate.py` without a transfer calculation.

The [proposed rate theorem](problems/honeycomb/bridges.md) relates the
exponential decay of that error to vertical monomer correlations.
Run `bash verify-bridges.sh` for **0.133893 < τ < 0.13394938** using
reflection and [first arrivals](problems/honeycomb/ascents.md).
Use `CHECK_CORRELATION=1 bash verify-bridges.sh` to repeat the three
correlation intervals and all 32,805 transition intervals with second
implementations.

Run `bash verify-cylinders.sh` for the previous direct calculation. The
[cylinder proof](problems/honeycomb/cylinders.md) bounds the bulk entropy
directly from strips of heights 22 and 24. Two implementations check the
same integer certificate in about 55 s total with 516 MiB peak memory.

Run `bash verify.sh` for the separate moment programme. Linux or WSL with Bash, GCC
supporting C++20 and unsigned `__int128`, diff and Python 3.10+ suffices.
No packages or network are needed. The full default run took about 132 s
locally. It builds in a temporary directory and leaves references untouched.

- [Results and verification coverage](problems/honeycomb/results.md) give the
  original and extended candidate enclosures and a second, slower check.
- [Model, proof and audit](problems/honeycomb/proof.md) derive the limit,
  enumeration, extremal bounds and rounding.
- [Higher moments and spectral bounds](problems/honeycomb/extension.md)
  cover the order-48 calculation and the finite-memory approximation.
- [Inverse activities](problems/honeycomb/inverse.md) derive the smaller
  rectangle cutoff and the order-58 moment computation. [Cycle states](problems/honeycomb/cycles.md)
  give the spectral certificate for that enclosure.
- [Literature](problems/honeycomb/literature.md) separates the published
  benchmark from numerical estimates and open priority questions.
- [Research log and hypotheses](problems/honeycomb/research-log.md) and
  [roadmap](docs/roadmap.md) describe what to try next.
- The [maintenance audit](problems/honeycomb/audit-report.md) records
  documentation, arithmetic and implementation cross-checks.

For rational bounds trusting stored ratios, run
`python3 problems/honeycomb/winding_paths.py` for the winding result,
`python3 problems/honeycomb/winding.py`, `python3 problems/honeycomb/necklaces.py` or the earlier
`python3 problems/honeycomb/cylinders.py`. For a quick replay trusting stored moments, use
`python3 problems/honeycomb/run.py` for the original candidate,
`python3 problems/honeycomb/radau.py` for the comparison through order 42,
`python3 problems/honeycomb/extended.py` through order 48, or
`python3 problems/honeycomb/high_order.py` for the current order-58
candidate and spectral bounds.

These are local computations with accompanying arguments. The portable
package passed the catalogue's local format and computation checks.
Independent review, external acceptance and priority remain open.
See [AGENTS.md](AGENTS.md) for research practice.
