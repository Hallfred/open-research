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

## 2026-12-18 · Residue lifting and geometric support

This follow-up by Codex retains the earlier model and reference outputs.
The [extension proof](extension.md) and [results](results.md) supersede
the earlier status of the moment checks. Same local toolchain and resource
policy as above.

1. **Resolved for K=48.** A monic Chebyshev polynomial makes the unknown
   integral small enough to recover M_k uniquely from one 64-bit residue
   and the preceding moments. Tested on point masses including both support
   endpoints. Reusing strip prefixes recovered the checked K=42 data in
   2.14 s and reached 48 in 24.62 s (about 238 MB). The older per-box
   enumeration agreed on every residue in a separate 74.10 s run. This
   checks the transfer code, with the same geometric cutoff. A 128-bit
   direct readout at 48 would fail since the last count takes 137 bits.
2. **Resolved upper-certificate feasibility.** A suffix of 17 axes
   allows testing loops through length 18. With H=10^6 and 230 updates,
   all 37,640 state inequalities certify ρ² ≤ 7.78. A degree-23 signed
   moment test gives ρ² > 7.753126. Tested the memory automaton against
   brick-wall paths through length 20, including transitions that discard
   older sites. Derived a separate convergence estimate by sine windows.
3. **Failed smaller trials.** Run `python3 -m experiments.memory` from
   this problem directory. At memory lengths 5 and 9 the first successful
   bound in the tested list was 7.82. At lengths 11, 13 and 15 it was
   7.79. Failure at 7.78 for these settings only excludes the witnesses
   returned by this particular rounding scheme and iteration budget.
   It gives no lower bound on the true norm or the relaxed norms.
4. **Numerical comparison.** At K=48 both support choices fix rounding
   to 15 decimal places. The lower bound exceeds the central Li et al.
   value by 5.4093 × 10^−16, within their stated uncertainty. The
   quadrature and direct Hermite calculations agree on all K=48 bins.
   The geometric certificate contributes a smaller improvement than the
   six added moments, while supplying a separate spectral statement.

The final default `bash verify.sh` passed in 67.24 s with six unit tests.
The optional full walk and alternate rectangle computations were run
separately. No remote CI or external review was performed.

### Outstanding tests

- **Open.** Obtain a genuinely different enumeration for M_43 through
  M_48. The current cached walk cost grows rapidly. Investigate merging
  reachable masks related by a permutation of the three axes and
  compressing deeper cuts before any long run.
- **Open.** Can the state graph be reduced by retaining only suffixes
  that are proper prefixes of forbidden short cycles? Compare transitions
  and weights with the present automaton before using larger memories.
- **Open.** Check earlier work on quantitative convergence of finite-memory
  tree norms and modular recovery from integer moments. Seek independent
  review before attributing novelty to either result.

## 2026-12-18 · Inverse marginal calculation and memory 24

Codex continued from a clean aa7e523. The baseline replay passed in
66.82 s. The model and prior reference files are unchanged. The
following timings use the same local toolchain and single-process
settings as the earlier record.

- **Resolved through 48.** The marked inverse correction cancels attachments
  at one vertex. Its support crosses each coordinate cut at least twice.
  This gave the [half-size cutoff](inverse.md). Tests at K=16 and 36
  agreed with earlier data. At K=48 the producer took 4.68 s and about
  81 MB, versus about 25 s for the earlier strip producer. All 49 entries
  agreed after a different integer recovery recurrence. A GCC undefined-behaviour
  sanitizer build also matched the original 29 entries at K=28.
- **Candidate extension.** At K=58 direct phase enumeration took 65.56 s
  and about 300 MB. Reflection reduced this to 41.79 s and about 285 MB.
  Compared all raw phase and direction coefficients byte for byte before
  reversion. Checked all three direction sums, per-shape zero cutoffs and
  a separate scalar inversion on C6. The original moments through 48
  agreed exactly. Orders 49–58 still need a distinct mathematical route.
- **Resolved state compression.** Keeping possible cycle prefixes and
  identifying isomorphic descendant trees yielded 1,351 classes at D=18
  and 29,759 at D=24. Comparing separate lists of class numbers initially
  failed because their numbering depends on traversal order. That test
  did not distinguish trees. Simultaneous refinement on the disjoint
  union matched roots for every even D from 6 through 18.
- **Spectral tests.** Rechecked the descendant embedding and sine weights
  in the window proof. Transitivity identifies the new origin, and
  integer translates cover the clipped root windows. Added the converse
  to the edge criterion by a resolvent and compactness argument.
  At D=24, a 400-step upward run at 7.775 failed the product check.
  The downward trial there stabilized without contradiction. Neither
  test rules out feasibility. At 7.774 the 600-step upper witness passed.
  At 7.772 the downward iteration gave a root contradiction within 300
  steps. This last conclusion is specific to T_24. The true lower test
  uses the 59 moments.
- **Resolved rounding.** The Radau and Hermite checks agree on the
  order-58 bins at scale 10^24. See [results](results.md). The default
  `bash verify.sh` passed in 131.78 s, 285 MB peak, with 11 unit tests.
  No external review or submission took place.

## 2026-12-18 · Maintenance and regression audit

Replayed `bash verify.sh` before edits; all stored references and order-58
checks passed. Checked every Markdown file for local links, recomputed all
three recorded moment-file SHA-256 hashes, and verified the order-58 widths,
improvement factors and 18-place rounding with exact integer arithmetic.
Reviewed all C++ implementations against their order and state bounds; no
concrete overflow, indexing error or undefined behavior was found.

Added fail-closed checks for malformed series and certificate parameters,
plus regressions for insufficient moduli and singular lower-witness input.
The final `bash verify.sh` passed, including all 13 unit tests. No reference
output or mathematical candidate was changed. The orders
49–58 remain unverified by a distinct enumeration; see the concise
[audit report](audit-report.md) for details and the precise proof hinge
recommended for independent review. This maintenance pass does not
constitute an independent mathematical review or external acceptance.

### Next session

Check the last ten moments via an alternative expansion. Start with
small-order enumeration of the biconnected marked subgraphs themselves
and their embeddings, or devise a different decomposition for the
direct pressure. Test the marked correction on another edge-transitive
lattice with existing published data before generalizing the code.
The binary product bound fails at k=59. The older Chebyshev lift has
a different threshold. Budget for the state graph and series storage
before increasing any order. A longer run needs checkpoints by box.

## 2026-12-18 · Periodic strips without moments

The user supplied a prior agent's proposed strip direction after the
maintenance audit. Codex developed the alternating-row argument, ran
the calculations and prepared the [proof and replay](cylinders.md).
The trace inequalities have [precedent](literature.md#periodic-strips--2026-12-18).
The other proposed approaches remain open.

- Charging each wrap independently gives a limiting allowance of
  (log 2)/(2H), over 0.014 at H=24. This rules out the desired precision
  from that estimate alone. Alternating rows instead give a positive
  semidefinite two-row transfer, allowing a difference of pressures.
- A scratch Python probe using unscaled two-column powers and decimal
  logs suggested the change from heights 8,10 to 10,12 would beat ACH.
  The fixed integer replay confirms it. At 8,10 only the upper endpoint
  improves. At 10,12 the interval lies strictly inside ACH. The observed
  rapid decrease motivated testing through H=24 within the 128-bit bound.
  No extrapolation enters a certificate.
- The rotated column trace fails on a 4 by 6 torus. Requiring a common
  multiple of the two heights closes both rotations and suffices for
  the limiting inequality. Direct deletion and explicit row counts
  agree on all five tested boxes.
- Stored the raw extrema from 36 normalized columns and one exact
  column at each selected height, then the outward decimal endpoints.
  The second implementation checked all fractions by subset sums and
  Euclidean division. Both scripts passed locally, including six new
  cylinder tests and all prior tests in the unchanged `bash verify.sh`.
  See [results](results.md) for exact comparisons. The new route uses
  no moment data and leaves the audit of orders 49–58 open.

### Next session

Review the two-row argument and rotated closure independently. Investigate
a quantitative convergence rate beyond the elementary inverse-height
bound. Compare against other honeycomb transfer work before judging
novelty. Keep larger runs separate pending a new arithmetic and memory
budget. The local checks do not constitute external review or acceptance.

## 2026-12-18 · Rotation classes and exponential bounds

The user suggested diagnosing the width, testing symmetry and twists,
and proving multi-height and convergence inequalities. Codex developed
the [proof](necklaces.md), implemented the replay and ran the checks.
The earlier cylinder and moment baselines passed before the new result
was recorded. All existing references were preserved.

- **Bottleneck resolved.** The ideal 22,24 height gap is at least
  2.097326880 × 10^−21. Removing all ratio uncertainty recovers less
  than 0.016% before display rounding. The next calculation therefore
  prioritized height.
- **Symmetry tested.** Rotation works through the horizontal and vertical
  passes when the fixed word changes. Reflection of the exact column
  does not justify identifying reflected entries of the scaled witness.
  Masks 1 and 2 differ by one at H=8 after 40 steps. Long-direction
  twists give the same infinite-length pressure by positivity, despite
  changing finite counts. Short-direction twists remain open.
- **Certificate provenance.** Ran the fixed 40-step recipe on all even
  heights 4–24, tested against full Python vectors through 14, then used
  the same recipe at 26 and 28. Stored the ten integer fields from each
  run. A second implementation checks the final scaled column and both
  ratio inequalities. The 114-bit input cap leaves exactly 14 bits for
  a pass. The proof stops at H=28.
- **Multi-height bound.** Derived the winding cutoff and geometric tail
  before comparing integer increments k=0 through 39 in a scratch
  calculation. Retained k=6,6,7 at H=24,26,28. The replay checks
  feasibility at both extremes for the entire infinite sequence of
  inequalities. This establishes optimality in that relaxation without
  any search during verification. The [reference](expected-necklaces.txt)
  came from the first rational replay. The direct strip comparison is
  retained separately.
- **Local evidence.** The new replay passed, as did the unchanged
  `bash verify-cylinders.sh` and `bash verify.sh`. The strongest interval
  shares a general identity with the moment programme but uses none of
  its enumerated coefficients. See [results](results.md) for the widths.

### Next session

Audit the short winding argument and the fixed-word changes independently.
Investigate whether one can bound the number or weight of paths with a
winding segment to sharpen the polynomial tail. Fitting a decay rate
would not justify such a bound. Compare with published cylinder work
before assessing novelty. No larger run or external submission is planned
without review.

## 2026-12-18 · Double-cover correction at fixed height

Following the winding-path proposal, Codex derived the [finite comparison](winding.md),
implemented the bounds and tested the counting identities. The original
rotation replay and `bash verify.sh` passed at baseline. The transfer
state space and existing reference files are unchanged.

- **Resolved at H=28.** On the 28 by 1024 torus, doubling the height
  excludes projected cycles crossing the vertical seam oddly. The
  probability of this event in two matchings supplies a two-sided
  correction. This adds information beyond the previous convex
  relaxation, so its optimality result still holds in its stated scope.
- **Rejected shortcut.** Switching one seam edge at a time also changes
  the parity test on contractible cycles crossing the seam twice when
  just one crossing has switched. That comparison alone cannot charge
  every loss to a winding cycle. Use the whole double cover with an
  explicit finite-length remainder.
- **Exploration.** Scratch estimates compared uniform contact weights
  and chord penalties. For a short cycle with L=2H+2b, charging all b
  possible chords at full cost overcounts monotone cycles. Averaging
  their chord count and identifying contacts across long gaps reduces
  the bound. The selected auxiliary weight 1.432, rational allowances
  and cutoff 192 are inputs to inequalities checked from scratch.
  The auxiliary weight changes only the sampling used in the proof.
- **Evidence.** The [new reference](expected-winding.txt) is the first
  exact replay of those fixed choices. Both endpoints improve, giving
  [width 17790/10^30](results.md). The tests check the cover identity,
  selected deletion ratios, every rooted walk count and the monotone
  composition counts. The updated `bash verify-necklaces.sh` and the
  original `bash verify.sh` passed locally. External review remains open.

### Next session

Challenge the sign and conditioning in the contact estimate and the
root multiplicities independently. Quantify the cost of allowing
nonbacktracking walks with repeated vertices. Try excluding local loops
before growing the transfer. Review quantitative lift bounds in the
literature before assessing novelty.

## 2026-12-18 · Weights of individual cycles and uniform height bounds

The user requested continued work toward a scientific contribution.
Codex developed two arguments at the existing computational scale.
Replayed the rotation and winding calculation and `bash verify.sh` at
baseline. No change to the physical model or prior data.

- **Diagnosis.** A scratch decomposition of the prior probability upper
  bound, expressed in per-vertex units of 10^−27 before the log
  correction, gave about 12.71 from monotone paths and 5.03 from
  everything else. Rejecting hexagons and requiring a legal last
  step reduced the latter to about 1.73 in a probe through length 110.
  Rejection alone cannot address the larger monotone contribution.
- **Fixed height.** Tested site deletion on straight, alternating and
  longer runs. The [selected calculation](paths.md) uses a depth-11
  interval recursion with three preceding rows, covers monotone cycles
  through length 72 and handles the two exceptional rows of cycles with
  one downward step through length 94. It also filters the remainder
  through length 192. The [reference](expected-paths.txt) records the
  first exact replay with those settings. Its width is 985/10^30.
- **General height.** Derived a [separate bound](rate.md) by summing
  horizontal runs with a two-direction generating function and bounding
  the fraction that close by a permutation argument. For the opposite
  inequality retained runs of lengths 1, 3 and 5 and bounded the
  zero-displacement probability by Fourier integration. Both sides
  contain the same central binomial factor. The two exponential bases
  still differ. No transfer data or fitted trend enters this argument.
- **Tests.** Compared three complete monotone examples to a finer
  explicit-coordinate recursion. Checked one-descent cycles by exhaustive
  enumeration through length 22 at height six and checked short-loop
  rejection with unpacked walks. The updated `bash verify-necklaces.sh`
  passed in about 62 s. The unchanged `bash verify.sh` passed as well.
  These are local checks and the full weighted sum has one producer.

### Next session

Review the combined contact, rotation and probability arguments, with
particular attention to bounds at the seam. Prioritize a separate replay
of the weighted sum and the all-height theorem. Investigate using local
deletion along long monotone segments to improve the exponential bases
and whether an exact rate can be proved to exist. No external review
or novelty claim has been obtained.

## 2026-12-18 · Cylinder error and monomer correlations

- **Hypothesis advanced to a proposed proof.** The even-height excess
  has an exponential base, equal to that of both point and row-summed
  absolute monomer covariances. [Derivation](bridges.md). Cutting at
  an arbitrary seam does not give a constant distortion estimate by
  locality alone. A horizontal segment can occupy order H sites at
  that seam. Short cycles instead have many possible single crossings,
  and the weighted mean load over these cuts is bounded. For open
  paths the first and last low-load single crossings isolate a middle
  piece that can be paired with a reflected piece of equal displacement.
  The lost ends have to make many extra crossings and are summable.
- **Numerical consequence.** Reflection makes the positive even-column
  sums log-convex on odd rows. Depth 30 at rows 3 and 5 gave τ > 0.133876.
  Including row 7 raises this to 0.133893. The [reference](expected-correlation.txt)
  records the three scaled intervals from the C++ coordinate recursion
  at 40 fractional bits. Python masks reproduced all six endpoints.
  `CHECK_CORRELATION=1 bash verify-bridges.sh` passed in 71 s with
  228500 KiB peak in a concurrent run. The small checks include exact
  path sums for all distinct pairs in a 4 by 4 box. `bash verify.sh`
  passed through order 58.
- **Limits.** This leaves the entropy enclosure intact. Neither a sharp
  finite-height prefactor nor a matching upper estimate for τ is known
  here. The argument depends on the earlier winding and contact proof.
  See [sources](literature.md) for precedents. Same-agent local replays
  do not establish independent review, novelty or acceptance.

## 2026-12-18 · Full path sum replay

The second [implementation](verification/path_audit.py) reproduced all
nine monotone count and weight triples by reversed enumeration with
reflected coordinates. It also matched the one-descent sums through t=19,
the walk tables through length 192, both rational probabilities, the
column pressure grid and the final interval. `bash verify-paths.sh`
took about 37 s and 227392 KiB peak. It shares the proof and reads the
stored ratio certificate. The reference and original producer are unchanged.

For planning, the approximate contributions to the width in units of
10^−30 are 335 from local monotone intervals, 385 from one descent,
167 from remaining walks and 51 from late monotone cycles, before the
pressure uncertainty, remainders and rounding. Thus improving the
monotone recursion alone would leave most of the current uncertainty.
The largest single term is the upper estimate on one descent.

## 2026-12-18 · First arrivals at successive rows

- **Hypothesis advanced to a candidate bound.** Follow the alternating
  path of matchings of G and G−v. Its endpoint has mass w(P)/R_v on
  a path P. Reaching row n and stopping there differ by at most a
  factor four in probability. [The derivation](ascents.md) tracks
  transitions between first arrivals, allowing arbitrary older deletions
  below the known horizontal runs. A dip resets memory. This is why
  transitions are enclosed uniformly over full paths.
- **Bottleneck.** With budget 14, one upper row sum alone is above
  0.175, so a maximum-row-sum bound with a constant witness would not
  beat 0.15353. The poorly controlled empty history is uncommon after
  successful transitions. Positive, nonconstant witnesses exploit this.
  Preliminary fixed-point arithmetic at depth 18 and budget 12 gave
  an upper ratio near 0.13395239. Depth 20 and budget 14 gave a small
  further improvement. Neither trial warranted extrapolating the rate.
- **Replay and provenance.** Chose depth 20, budget 14, 40 fractional
  bits and eleven applications to the all-ones vector for the replay.
  No fitted values enter the witnesses. Exact componentwise comparisons
  on 2187 histories give 0.13388496 and 0.13394938 as strict lower
  and upper bounds on the lower and upper row-sum rates respectively.
  A separate integer recurrence that dropped the oldest runs from
  over-budget words reproduced the extrema through 12 decimal places.
  Python scalar recursions along the horizontal rays reproduced every
  one of the 32805 C++ intervals. The short C++ example also agreed
  under undefined-behaviour sanitization. The [reflection lower bound](bridges.md)
  is stronger, yielding **0.133893 < τ < 0.13394938** in combination.
- **Pending review.** Check the conditioning at first arrivals and
  reset rule along with the bridge and double-cover proofs. Prior work
  on disagreement paths is recorded in [literature](literature.md).
  The two local implementations share the mathematical bounds. The
  height-28 entropy interval is unchanged. Seek sharper estimates for
  one descent there, and consider remembering short excursions for
  the asymptotic rate. No novelty assessment or external review follows
  from these checks.

The final `CHECK_CORRELATION=1 bash verify-bridges.sh` passed in about
103 s at 228552 KiB peak. `bash verify-necklaces.sh`, `bash verify-paths.sh`
and `bash verify.sh` also passed in this session.

## 2026-12-18 · Standalone certified-computation package

- **Question.** Can the catalogue benchmark be improved with only Python
  3.12 and a short proof that is independent of the long moment and
  winding arguments? Yes in local replay. The [three files](certified/)
  use the row Gram trace and powers of the actual two-column product
  P. Its entries are at least one, so tr(P^s) dominates the sum of
  entries of P^(s−1). Positive component ratios now suffice to bracket
  the exponential growth of the traces without any rotation convention.
  Power iteration only supplies positive integers for the inequalities.
- **Design and provenance.** The order-24 Radau fallback already
  improves the benchmark with published inputs. Chose direct counting
  to avoid relying on transcribed data. Heights 16 and 18 took about
  8 s on the host and gave width 427753119/10^24. Heights 18 and 20
  took about 37 s, with the same proof and width 7223679/10^24.
  Chose the latter for ample resource headroom. The [claim](certified/claim.json)
  is the exact decimal rendering of the first higher-pair output,
  independently anticipated from the rotation quotient. The program
  reads no file. No previous references or research bounds changed.
- **Contract replay.** Used the [upstream files](literature.md#portable-certificate--2026-12-18)
  in a temporary directory. Staged a copy of just the three files under
  `evidence/physics/honeycomb-lattice-monomer-dimer-entropy/local-replay-1/`.
  The name is a placeholder. Ran `physics_evidence_check.py` for the
  matching placeholder author and problem ID. Ran `physics_run.sh` with
  `PHYSICS_SANDBOX=unshare`, Python 3.12.16 first on PATH, a single
  CPU via taskset and prlimit caps of 2000000000 bytes and 600 CPU seconds.
  The upstream wall timeout was 600 s. Format and exact comparison passed
  in local checks. Docker was unavailable. This mode isolates networking
  but retains access to host files. The comparator rejected either
  endpoint moved inward by 10^−24, reversed endpoints and JSON numbers.
- **Cross-checks.** `bash verify-certified.sh` passed under Python 3.12.16.
  Matched all four stated free-box counts. Checked the torus with both
  finite graph deletion and row traces, including 4 by 6 where a
  one-column rotation can give a twisted trace. Recomputed both quotient
  records with the C++ implementation. Testing exponentials against the
  one-column ratios confirmed both output bins without the log series.
  These checks are separate from the three-file calculation.
- **Scope.** This is an AI-prepared local candidate. Independent review
  of the proof and program remains the next step. Neither external
  acceptance nor an exact analytical solution follows from the replay.
  No external submission, reservation or reviewer contact took place.

The baseline and final `bash verify.sh` runs passed through order 58.
The three package files were byte-identical to the copies used by
the upstream check at the end of the session.

## 2026-12-18 · Polynomial traces and submission

The owner authorized submission. The earlier assessment overlooked open
GitHub proposals. The 18/20 certificate substantially overlapped pending
work, and several [other proposals](literature.md#pending-proposals--2026-12-18)
claim far more digits. Kept the portable proof locally and submitted a
distinct calculation. No comparison here establishes priority.

The previous convexity argument only optimizes over strip pressures
subject to its stated constraints. It loses the common power sums at
a finite circumference. [The new argument](filtered/README.md) uses
local vacancy contraction and random deletion order to recover those
sums with explicit errors. A signed polynomial improves the lower
bound enough to reduce the second eigenvalue cutoff from 0.04 to
0.024. A square gives the upper test. On the normalized traces from
heights 4 through 26 the resulting width is 137651/10^36.

For provenance, first tried heights through 24 at 116 bits. Extended
to 26 with four 48-bit limbs, a 160-bit trial vector and 54 steps.
For the polynomial search, used the midpoints of the scaled power sums.
A first ratio estimate of the leading atom made the linear solve poorly
targeted. Instead started near the old winding estimate and refined
with a preliminary signed test. For each direction repeated the linear
solve described in the proof five times with the preceding inverse
polynomial bound as target and leading coefficient 10^16. Only the
resulting integer trials enter verification. The final exact fractions
from the first full table determine the claim.

The upstream format checker and physics_run.sh at b1370d8468a9e81bd8faebd175b005c0defe516d
passed locally with CPython 3.12.16 and NumPy 2.2.6 in unshare mode
on one CPU under a 2 GB address-space limit (89 s, 640444 KiB peak).
The five filtered tests passed. All twelve transfer brackets overlapped
the separate C++ bounds. A separate [direct power check](verification/trace_bins.py)
passed on the full ratios and rejected moving either endpoint inward by
10^−36. It was added to the full test after its separate run.
The earlier verify-certified.sh and verify.sh also passed.

Submitted [#316318](https://github.com/lefttosolve2/open-math-agents/pull/316318)
as Hallfred, disclosing Codex GPT-6 and no lease. The public head
f4cfb95c1ae3078539d7c6093dc64c515f3f1a88 has the verified tree and adds
only README.md, claim.json and run.py from filtered/. GitHub confirmed
creation. Follow up on that PR for review and public checks. Submission
does not establish acceptance, an exact value or novelty.

## 2026-12-29 · Open strip baseline

Started from main 68f07c7. The portable height-18/20 certificate
replayed locally. The rational rate checks passed, as did 13 of 14
tests across test_bridges, test_winding and test_filtered with one
optional skip. Kept all earlier reference outputs unchanged.

A question about information loss in an open strip led to
[boundary.md](boundary.md). Its observable is the squared error of a
low-rank fit to the full table. Contracting the internal seam in a
three-way copy-tensor construction loses the output to which the
arithmetic mixed-error lower bound applies. Instead we used the
existing ordinary row trace and matching lift, with the half weights
made explicit. This argument has no arithmetic tensor theorem as a
dependency.

Adapted a prior AI-assisted small-case check to integer row matrices
and added anisotropic activities. Both standard-library tests passed.
Ten finite counts agreed with a separate vertex-deletion recursion.
A direct cycle inclusion-exclusion on the four-by-four torus checked
the lift probability. These checks cannot identify a limiting law.
No entropy record, independent human review or priority claim.

## 2026-12-29 · Pressure ratios and finite depths

[Boundary proof](boundary.md). Applying log convexity directly to log
partition functions gives convexity of the pressure excess. The ratio
claim needs log convexity of that excess. We instead removed the top
eigenvalue, used power sums on three adjacent depths at one common
width and bounded the relative linearization error using the prescribed
zigzag. This extends to each fixed pair of positive activities. Limits
as an activity tends to zero or infinity are outside the argument.

For the finite question we removed the unknown entropy and used
trace ratios to bracket the largest eigenvalue. The rational check gives
the exact crossing between widths 8362 and 8364 at depth four and
1% relative Frobenius tolerance. The bracket first leaves a width gap
at depth eight. The test explicitly requires an inconclusive result
inside one gap. No asymptotic theorem enters these finite comparisons.

Replay on Windows with Python 3.12.14 and GCC 16.2.0. Initial Bash
invocation lacked g++ on PATH. With MinGW, Git Bash, python3 mapped to
the installed interpreter and diff ignoring only trailing CR, the root
`bash verify.sh` passed. Built verification/necklaces.cpp with -O3,
C++20 and OpenMP. All six test_necklaces checks passed and all thirteen
heights 4 through 28 reproduced necklace-ratios.txt. All three tests in
test_boundary passed. No reference file changed.

## 2026-12-29 · Counting more than the void event

The earlier pressure comparison for zero loops uses the same underlying
identity as the predicted void probability. It cannot check higher moments.
We therefore tracked connections and crossing parity while gluing columns.
[Methods and bounds](loop-counts.md). The full short transfer agreed
with the single-layer total and double-cover constant for every even width
4 through 20 at height four. The second factorial moment divided by mean
squared at N=20 was about 0.9926892650. No independent-loop assumption.

An initially tempting shortcut, tracing only the current boundary, is
biased by horizontal winding. At 4 by 4 the raw trace at z=1 gives
123554589 instead of 125619264. A regression test preserves that
counterexample. At width 18830 an explicit tail bound and a stochastic
matrix contraction make the shortcut usable with outward rounding.
A finite-difference calculation through degree 18 with 1700 fractional
bits gave TV against Poisson(2) in [0.000049648188, 0.000049648190].
The committed 37-node rational interpolation narrows this interval
and reduces the required precision. Both approaches share the transfer.
The four fast loop tests and three command-line calculations passed.
The first eight probability intervals, both moments and both distances
are recorded in the proof. Neither a fitted Poisson parameter nor the
entropy interval is used to compute the count generating function.

## 2026-12-29 · The total count and the positions

The [spatial note](spatial.md) now separates three possible statements.
A spectral Poisson variable describes sampled singular values. A second
law describes the actual number of odd cycles. A third controls counts
simultaneously in disjoint sets of columns. A void identity only fixes
one probability.

The AI-assisted argument combines a vacancy message, conditioning on a
labelled cycle, a deletion coupling and Poisson approximation. The
first version charged every affected vertex in a band as a possible
cycle. Each cycle touching it occupies at least 2H distinct vertices
within a band enlarged by H. Counting these once reduces the error
factor from quadratic to linear in H. The scalar size-bias argument
handles arbitrarily large means by retaining the true mean. To identify
the pressure prediction, transfer short-cycle intensities from width
100H where a log void estimate is stable. Taking logs at arbitrary widths
would amplify small absolute errors.

For the height-20 example the original pressure estimates left a
mean mismatch above 50 parts per million. The eigenvalue comparison
at width 1000 reduced the twice-entropy bracket about 208-fold. A
separate rational implementation reproduced all seven example widths
and rounded bounds. The combined ten boundary, count and spatial
tests passed with Python 3.12.14. These tests check local arithmetic.
No human proof review, formalization or priority determination.

## 2026-12-29 · The limits of independent locations

The [exclusion note](exclusion.md) tests the converse of the spatial
estimate. Lift two proper horizontal projections separately. A loop's
leftmost vertex needs its right edge. Combined with cylinder separation
this excludes neighboring or repeated starts. We extended the mark
convention to every proper projection, including cycles longer than
12H. The upper bound had allowed an arbitrary mark on all long cycles.
Keeping that flexibility would invalidate this geometric step for long
proper projections. The full-projection exception has a 4 by 4 example.

The first lower bound used a common Poisson intensity. A subset count
and thinning give the asymptotic obstruction even if every intensity
can be chosen separately. An explicit example at height 16 uses just
disjoint column pairs and the pressure interval. The two upper bounds
on one minus spatial TV were below 4.59e-12 and 2.55e-13. These are
derived error budgets on a hypothetical large torus.

An exact transfer for straight zigzags found a 144.34226-fold enhancement
at separation two relative to twelve at height 12 and width 24.
Inserting seam edges gives a lower bound exponential in height. A second application of the
vacancy recursion improves the base from 10/9 to 29/25 before
squaring for two matchings. These
are two prescribed shapes. The unresolved issue is their weight among
all shape pairs. See the [new question](../../discovery/candidates/winding.md).

All sixteen local tests across five modules passed. The new checks cover
90 small lifted cycles, the full-projection exception, the cyclic
independence polynomial, both finite separation cases, residual
vertex deletion and the contact inequality. The GitHub baseline
workflow runs verify.sh separately. The proofs remain AI-assisted
candidates. There has been no external submission or human review of
these winding statistics.

## 2026-12-29 · Vertical tilt and a residual-graph estimate

The earlier rooted estimate paid for all paths of at least $2H$ steps.
Vertical displacement is more specific. We tried weighting each upward
step by $t$ and each downward step by $1/t$. A single symmetric vacancy
function spends too much on other continuations. The [two functions](tilt.md)
use parity to place the entire upward allowance on only one outgoing
edge. With a cut from even to odd, every path ends at the same even
target and no terminal bound is needed at an isolated odd vertex.

The tilted argument gives a uniform estimate on the graphs left after
conditioning on a loop. It also controls the two-row eigenvalue ratio
by fixing width first. The earlier spatial argument now has a smaller
sufficient width restriction, leaving the sharp transition unresolved.
The constants were checked with rational majorants. Small weighted
and vertex-deleted tori passed direct path enumeration. The unmodified
root verification passed through order 58 on this checkout before
integration. This is an AI-assisted derivation awaiting human review.

## 2026-12-29 · Contact after summing over shapes

[The labelled transfer](contact.md) fixes the first occupied column
of each distinguished loop. The remaining matchings are independent
on the unused vertices. A central slab with two buffers gives finite
bounds for all sufficiently wide tori. Bounding a missed pair by the
single-loop tail alone lost too much relative precision. Conditioning
on the exact other loop keeps the same rooted estimate on the graph
after deleting that loop.

All heights in the table gave an excess above independence. At the
first allowed separation it fell from roughly 2.12 times baseline to
1.59 as height increased from four to eight. Several larger separations
show movement in the opposite direction. The contact value by itself
is a poor proxy for the full error in the spatial law.

Two height-eight runs used 20 central columns and 50 columns of buffer
on each side. The second produced the saved exact fractions in about
247 seconds with a sampled working set near 532 MB. Both used the same
transfer. The separate small-graph checker generates cycles directly
and uses vertex deletion. It includes overlapping shapes, both offset
parities, and the forbidden nearest-neighbour case. No asymptotic
conclusion follows from these heights.

## 2026-12-29 · Two-sided pressure estimates

The height-28 component ratio envelope lost too many digits to use
the fourteenth trace effectively. Rotation gives a left trial vector
from the right trial vector, including the small asymmetries in its
rounding. Pairing them and using a common transition at the empty
mask makes the estimate quadratic in the component spread. We
retained the original tables and all previous comparison outputs.
The opt-in C++ path adds three integer scalar products to each record.
See [derivation and trials](paired.md).

The initial degree-14 trial kept width 640 and a 0.024 support cutoff.
It narrowed the previous local interval by about 228 times. The
path-tree bound allows width 128. A nonnegative auxiliary polynomial
then rules out every complementary eigenvalue above 0.0185 on the
scaled matrix. Using the ladder for the first trace gives a degree-six
square on both sides. The final improvement is about 530.34 times.

A separate integer replay used a direct Taylor series through degree
110, the ladder and signed trace inequalities. It accepted both
endpoints and rejected both changes of one final decimal place
inward. These are checks of this proof's inequalities. They have no
bearing on whether tighter bounds hold. Other approaches claim
far more digits. The contribution sought here is an economical
improvement using the existing witness set.

Two full height sweeps reproduced all thirteen new records. On the
second Windows run heights 26 and 28 took about 40 and 123 seconds
respectively with two OpenMP threads. The first ten fields still
agreed with the older records at every height. All five test_paired
checks passed, including direct full-mask calculations through height
14. The original root replay passed earlier in this session. The
new result is AI-assisted and has no external validation.

## 2026-12-29 · A criterion from local pairs

The contact pilot suggested that the enhancement can move between
separations. A signed sum of pair correlations can hide cancellations.
The [pair criterion](pair-criterion.md) instead uses squared differences
weighted by the two corresponding probabilities. The cutoff is local
in height. Its critical input is control of missing marks even after
conditioning on a long run of absences. The proof uses induction on
the collection of forbidden labels and a uniform locality bound.

A second [argument](pair-distance.md) compares the actual distance
to the distance between two vectors of Poisson counts. Keeping the
multiplicity term is essential. The likelihood must be clipped before
using convergence in probability, since a likelihood can be large on
a set with tiny comparator probability. Three exact checks on auxiliary
probability laws passed. A separate AI review examined the conditioning
step and the comparison with arbitrary intensity vectors. Independent
human scrutiny remains necessary. The contact replay sums over all
lengths and requires an explicit tail allowance before use with the
short-cycle criterion.

## 2026-12-29 · Keep the translation phase

The [mixed-trace argument](skew.md) answers the earlier roadmap question on using translation symmetry. When the two ends of a vertical period are displaced, a two-column slice can follow the displacement with just one mask bit per row. A reflection of that mask reverses the gate order and supplies the matching left witness. In the width-128 row transfer the displacement appears as a cosine factor in a joint trace. The signed tests now use thirteen coefficients each. This avoids increasing the largest straight cylinder.

For reproducibility, the 36 new records were generated with 22 iterations of an integer two-column witness. Separate builds with GCC 16.2 at `-O2` and `-O3` reproduced all records. The [three checks](verification/test_skew.py) passed for graph deletion versus two transfer directions, arbitrary-precision witness reconstruction through height ten and both endpoint thresholds. The [Node.js replay](verification/check_skew.cjs) independently reached the same bracket via Laurent polynomials, rejecting a one-unit tightening of either end for these tests. It shares the same recorded inputs. This remains an AI-assisted candidate proof pending outside review.

The thermal-memory calculations on the separate research branch have their own checks. The original repository-wide honeycomb moment replay through order 58 passed again before these additions. Its reference outputs were kept intact.

## 2026-12-29 · Two loops at the single-loop squared rate

An attempted bound by the sum of two products failed on a tree and
on a four-column slab. This led to the [auxiliary vertex](path-cap.md)
at a real zero of a partition polynomial. Keeping the residual square
gives a distance between targets. The [local replay](verification/test_path_cap.py)
checked both sides, the vector coefficients, a through-vertex inequality
and positive and signed auxiliary weights on 138 examples. The graph
weights of the original model stay nonnegative.

The [common-cut calculation](pair-rate.md) first reduced the exponential
rate to a supremum over two-path matrices. Repeating reflected stacks
with an extra excursion transfers the far-pair lower bound to prescribed
minima. The path inequality then gives the matching upper bound. A
separate row scan with residual two-color masks checked 16 counts
against direct enumerations, 3,432 excursions and strip brackets
through total width 12 with buffers 0 and 2. Four regression tests
passed. The buffer is important because nearby free walls change
the finite-strip rate.

These are AI-assisted proofs pending review. The strongest immediate
test is the size of the residual factor $J_H/\rho_H^2$. An exponential
gap is excluded by this argument, while a power of the height or
even a logarithm would still matter at the proposed threshold.

## 2026-12-29 · Recover the lost row sign

The [angular argument](angular.md) keeps the phase of the one-row
transfer, which admits odd heights with odd horizontal displacement.
A direct representation with pending seam edges would need extra
state bits at large displacement. A lattice rotation removes that cost
by relating pressure limits. This required a separate bound on finite
width after returning to the original period. The contraction applied
to twelve slices also sharpened the witness error on the earlier skew
records without changing their stored integers.

The 77 additional records were produced twice with GCC, 34 integer
iterations per witness and a maximum transfer height of 22. All
five tests passed, including small graph counts, all the rotation
maps and the threshold perturbations. The independent Node replay
used a different exponential series, polynomial expansion and
rounding grid and confirmed all 208 moments needed for the tests.
At either end a one-unit tightening at 48 decimal places failed the
chosen tests. Mathematical review is still needed, particularly for
the passage from a rotated subsequence to width 156. No earlier
reference data changed.

## 2026-12-29 · Locate the missing square root

The row mass can be bounded above and below by constants times
$\tau^n$. An exact [three-vertex comparison](path-cap.md) bounds
the weight of paths visiting a specified row site. Normalized reflection
then permits a self-adjoint contraction on vacancy observables. The
[block estimate](row-tail.md) avoids a factor from summing individual
pointwise estimates. Its exponential tail beyond linear displacement
is necessary for unrestricted horizontal paths.

To obtain the opposite concentration estimate, expose the signs of
straight runs between adjacent single crossings. Locality controls
mixed differences of their log weights. The [interval expansion](row-anticoncentration.md)
leaves a positive density of independent signs with high probability.
[Trimming and reflecting](slab-load.md) gives a lower bound of the
same order for winding, and the [local argument](row-local.md) also
covers all endpoint parities. This reaches the proposed power of
height up to constants. The constants in the proof are far too loose
for a practical numerical bound.

Four exact regression tests passed. A separate AI proof audit caught
a missing step when taking the lower path inequality to the plane.
Finite subsums suffice for an upper bound. For the lower bound the
added uniform tail is $4(3/4)^r$ for either path of at least $r$
edges across both pairings. The finite comparisons passed again.
Independent human review and priority checks remain open.

## 2026-12-29 · Control the whole path, including gaps between good cuts

A pointwise Gaussian displacement estimate does not by itself bound
the span of a loop without a loss from the number of rows. The
[chaining argument](pair-chaining.md) represents each row by its
last usable cut. A piece with no such cut is exponentially unlikely
because it has many vertical crossings or many sites. A product
comparison at only two cuts at a time gives a displacement bound for
all pairs of times. Dyadic subdivision then bounds the maximum.
This gives the proposed square-root upper bound on the normalized
pair sum. The remaining issue is a lower bound of the same order.

A separate AI audit checked the cubic graph completion, load splitting,
proxy delays and summation over gaps. Five finite tests cover these
ingredients, including a shared spare edge and a vertex with three
missing edges. Neither the tests nor the audit certify the asymptotic
argument.

## 2026-12-29 · A negative answer for the original spatial test

**Hypothesis update.** The proposed sufficient condition $N\Delta_H^2\to0$
fails under the [new argument](spatial-threshold.md). For the revised
test the parameter is $N\sqrt H\,\Delta_H^2$. The extra factor comes
from suppressed pairs across a growing interval of distances.
The count alone can remain close to Poisson with its actual mean.
The proof includes a direct event separating the spatial laws at a
specified width. It also gives a stronger statement for every fixed
distance, with a logarithmic loss in the bound.

Two attempts to shortcut the boundary step were set aside. Conditioning
a single path on the deletion of another can change its weights
exponentially, and cutting away a half-plane changes the matching
law at the wall. Instead, the [bridge at a global minimum](wall-survival.md)
gives a survival estimate under the original plane weights. A
[decaying field](soft-wall.md) then enforces a relaxed wall inside
the two-path comparison. A regular pair with close minima has many
usable cuts near the same wall. Counting only those cuts balances
the four terminal factors against the shorter interval of eligible
roots. The proof requires estimates uniform in both height and gap.

AI-assisted checks included a separate reading of the wall estimates,
the cost of re-rooting and the exceptional sets. The bridge tests
checked 10,440 small concatenations with tied minima and unequal
displacements, plus a direct matching comparison. The monomer-weight
tests checked 216 one-site derivatives and 36 path sets. Another test
enumerated pairs of loops on the six-row cylinder to check their
order and the common wall in a window at the minimum. The tests
are finite. Independent review should prioritize the proof of the
two-point criterion, multiple uses of locality, the passage to the
plane and the count of allowed roots. No external claim was submitted.

## 2026-12-29 · Session handoff

- **Numerical result.** [Single-row moments](angular.md) reach 43 rounded places. The two endpoint implementations share their integer records. The next audit should rederive the tilted-period error at width 156 before attempting a higher degree.
- **Analytic result.** The [cylinder correction](row-local.md) is bounded at order $\tau^H/\sqrt H$. The [threshold](spatial-threshold.md) includes a direct counterexample and a block-count proof for unequal Poisson means. Separate AI reviews of the criterion, range and wall arguments found no further material defects. They do not replace outside mathematical review.
- **Open.** Establish an actual leading constant for the cylinder correction. One possible approach is to split at successive single crossings and study the resulting transfer with a history of earlier deletions. For a path of $l$ vertices the matchings of its own edges alone give $w(P)\le F_{l+1}^{-2}$ with $F_1=F_2=1$, uniformly after deletions off that path. Between successive single crossings every intermediate boundary is crossed at least three times. This suggests summable tails for the block expansion. A renewal limit, a spectral gap and any trace normalization all require proof. The limiting spatial error at critical width is also open.
- **Checks.** The final combined run passed 55 unit tests covering boundary, winding, transfer and spatial calculations, plus the separate path and wall enumerations and the Node endpoint replay. The earlier repository-wide moment verification through order 58 also passed. All claims are local candidates. No submission was made.
