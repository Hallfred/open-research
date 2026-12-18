# Research log and hypotheses

## 2026-12-18 · Repository and baseline

The supplied workspace contained one problem, the proof in the root README,
an invocation guide, agent instructions, a shell replay and a five-minute
GitHub Actions job. The visible .git directory was empty and read-only.
Git status could not establish history or tracked changes. Left identical
download metadata sidecars alone and ignored future ones. Preserved the
original C++, Python, 29 integers and JSON byte for byte. Expanded the root
instructions, moved the mathematical argument into the problem with a full
derivation, and kept [results](results.md), [sources](literature.md) and
[priorities](../../docs/roadmap.md) in the workspace.

Baseline `bash verify.sh` passed in 6.1 s and standalone `run.py` in 0.29 s.
The old replay regenerated data using its original producer. The published
prefix was transcribed inside the consumer, and the node selection,
boundary limit and final four moments needed separate scrutiny. No defect
was found in the original enclosure. See [proof](proof.md) for the
resolvent derivation, overflow check, signs and logarithmic bounds.

## 2026-12-18 · Independent checks and extension

1. Compared ACH p. 15 with all 25 published even moments. Derived a
   finite-lattice extraction from log Z using connected supports, both
   translations and four rectangle diagonals. At K=28 the C++ implementation
   agreed with all 29 entries in 0.17 s excluding compilation. Also ran
   this order under GCC undefined-behaviour sanitization. Direct Hermite
   basis integration with a range-reduced logarithm put both endpoints
   inside their asserted rounding bins. Reconstructed all original rounded
   nodes using the orthogonal recurrence.
2. Extended the rectangle calculation to K=42 (about 25 s, 121 MB).
   Preserved the 14 new coefficients separately. A second implementation
   with exact packed Python integers, occupied vertices, Newton sums and
   explicit smaller-box subtraction agreed through K=42 (97 s, 120 MB).
   Both use the same geometric cutoff. See the results page for commands.
3. Derived and implemented a rational evaluation of both extremal Radau
   integrals via the annihilating polynomial and a logarithmic Chebyshev
   series. Compared K=24,28,42 at 84 terms, then independently checked
   K=42 with 21 rounded interior nodes per endpoint and 96 log terms.
   Both routes yield the extended enclosure in the results table.
4. Added box and three-atom tests. The initial 1×1 test compared a
   trailing zero coefficient against an absent term. Zero-padding the
   edge-subset oracle to the requested order fixes the representation.
   Production calculations and reference values were unchanged.
5. A two-layer representation of the lattice makes the first two levels
   of path symmetry explicit. A separate walk-tree program reached K=32
   in 5.3 s and matched all entries, including M_29 through M_32. It shares
   the original first-excursion recurrence and is independent of the boxes.

The final expanded `bash verify.sh` passed locally in 36.46 s.
Environment reported Linux x86-64, AMD Ryzen 9 7900, GCC 15.2.0 and
Python 3.14.4. Single process per computation, deterministic, no random
seeds, packages or floating-point decisions in the enclosures. Timings
are local observations. No CI execution or outside review inferred.
This audit, new code and records were produced with OpenAI Codex in
response to the user's research brief. Prior authorship is unverified.

## Hypothesis register

- **Resolved for this data.** The walk-tree coefficients through depth
  32 agree with the independent finite-box calculation. The additional
  coefficients through 42 have two implementations of one method.
- **Rejected.** Doubling just one phase in formula (2) is invalid even
  though either phase has the same infinite-volume limit. For K=8,
  replace D by twice the edge count of each box in a single phase
  (k=1). The diagonal combination gives −12 for phase 0 and 18 for
  phase 1. Their mean is the correct degree 3. This refutes that shortcut
  for finite differences, without restricting other ways to exploit
  symmetries. H(2,3) itself has 18 matchings versus 10 in the shifted box.
- **Rejected.** Equality of printed intervals would detect every erroneous
  coefficient. Adding 1 to M_42 in memory and calling `enclosure` leaves
  both 20-place outputs unchanged. Keep the coefficient comparisons.
- **Resolved for support plus moments.** Optimising the original nodes
  cannot even change the outward 15-place bins with K=28. Extra structure
  could still constrain genuine matching measures. A direct 42-term
  Chebyshev sum with the uniform tail alone allows width 2/(43·2^42),
  about 1.06 × 10^−14. This only rules out that particular tail estimate
  as a replacement for the tighter Radau calculation.
- **Open.** Priority for these coefficients and bounds, a distinct route to
  K>32, and sharper constraints specific to the honeycomb measure.

## Follow-up proposed after the first session

First scrutinise the connected-support cutoff and phase averaging with
fresh eyes. For K>32 investigate caching path subtrees by the forbidden
sites within remaining depth. Prove the cache key sufficient before
relying on the gain. Then assess an improved support bound via
a positive test function on trees of paths with a short forbidden suffix.
An upper bound needs a proved domination of all paths. The growth rate
alone is insufficient justification. Before increasing K past 42 replace
the modular lifting bound, estimate memory and time, and plan checkpointed
per-box jobs. See the literature file for outstanding priority checks.

## 2026-12-18 · Cached walk replication

The working tree now had usable Git metadata at 2a93187 and started clean.
The baseline replay passed again. Caching by the two reachable vertex
masks in the ancestor-deleted lattice reproduced all entries through
K=36 in 2.48 s and K=42 in 91.81 s (about 88 MB, one process, GCC -O3).
Thus a mathematically distinct route now covers M_33 through M_42 too.
The proof explains the key and a stronger integer bound. An extra cache
at remaining depth 8 took 2.21 s versus 2.47 s at K=36 with about 17 MB
extra in an instrumented trial. Retained the simpler two-cache version.
Use the optional full check locally to avoid relying on CI runner speed.
