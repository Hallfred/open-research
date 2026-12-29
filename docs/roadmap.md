# Research priorities

## EV scheduling

**Targeted review complete · 19 December 2026.** Keep the
[nine-page draft](../problems/ev/notice-paper.typ) at `1547f97`.
The [recheck](../problems/ev/review/findings.md) requested no changes.
The next decision is whether to seek human mathematical review.
External contact and submission require separate approval.

1. Keep the [Wang comparison](../problems/ev/literature.md#ev2-source-check)
   qualified as abstract-only. If full text becomes available, check
   whether the region covers every feasible profile and one irrevocable
   policy serves all continuations. Priority remains open.
2. Reopen the forward proof only for material new evidence. Leave
   continuous rates and selective disclosure parked.
3. Keep [inverse realization](../problems/ev/inverse.md) separate.
   The [four-entry cover](../problems/ev/four.md) and [five-entry
   exchange](../problems/ev/exchange.md) give a natural stopping point
   through five entries. Larger cases and solver-free alternatives
   can wait for a separate decision. No part of the draft depends on
   their resolution.

## Honeycomb programme

### Winding statistics · 29 December 2026

The [open boundary calculation](../problems/honeycomb/boundary.md)
led to a [physical count calculation](../problems/honeycomb/loop-counts.md),
a [proposed spatial law](../problems/honeycomb/spatial.md) and a
[regime where independent positions fail](../problems/honeycomb/exclusion.md).
These address statistical mechanics and leave the entropy benchmark intact.

1. **Review before extending.** Independently audit the projected
   cycle parity, the uniform spectral estimate, the deletion coupling,
   the transfer of intensities from width 100H and the exclusion proof.
   Check the [literature record](../problems/honeycomb/literature.md)
   for other formulations. Keep the finite 4-row result separate.
2. **Audit the proposed disproof.** [The spatial question](../discovery/candidates/winding.md)
   now has a [candidate answer](../problems/honeycomb/spatial-threshold.md).
   Check the [criterion](../problems/honeycomb/pair-criterion.md),
   [path comparison](../problems/honeycomb/path-cap.md),
   [control over gaps](../problems/honeycomb/pair-chaining.md),
   [wall survival](../problems/honeycomb/wall-survival.md) and
   [temporary field](../problems/honeycomb/soft-wall.md). Then study
   the profile when offsets grow like $\sqrt H$ and the limiting
   distance in the transition window.
3. **Longer-term analytic target.** Derive or rule out
   $\Delta_H\sim C H^{-1/2}\tau^H$ with $0<C<\infty$.
   The [local proof](../problems/honeycomb/row-local.md) now gives this
   scale up to two unspecified constants. Determine whether the
   normalized multiplier converges. Audit the [row-tail argument](../problems/honeycomb/row-tail.md)
   and [run expansion](../problems/honeycomb/row-anticoncentration.md) first.

### Entropy and correlation estimates

**29 December 2026.** Check the [paired estimate](../problems/honeycomb/paired.md)
first. Review rotation of the left witness, the common-column
contraction, the 57-bit split, the special first trace and signs in
the gap test. A new trial at higher height should justify its resource
cost against this baseline. The [mixed traces](../problems/honeycomb/skew.md)
now retain the translation phase. Audit the seam orientation,
reflected witness, nonnegative filters and both integer replays.
The [single-row argument](../problems/honeycomb/angular.md) uses odd
heights and rotations. Audit the phase convention, the lifted path-tree
radius for the rotated cylinders and the returned finite-width error.
Reassess numerical extensions against the pending work in the source
review. The winding questions below the exponential scale currently
offer a clearer way to learn something about the physics.

The [honeycomb audit](../problems/honeycomb/results.md) now covers
orders through 42 by walks, 48 by log derivatives, and 58 by edge
marginal inversion. The [cylinder calculation](../problems/honeycomb/cylinders.md)
and [rotation quotient](../problems/honeycomb/necklaces.md) give a
separate route without enumerated moments.

The [standalone proof](../problems/honeycomb/certified/README.md)
and two accompanying files have passed the catalogue tools locally.
Prioritize independent mathematical review of the row trace, conversion
from two-column growth to per-site entropy and integer transforms.
The owner authorized a Left to Solve submission. Check the [research log](../problems/honeycomb/research-log.md) before any follow-up. Prioritize review of the [polynomial trace calculation](../problems/honeycomb/filtered/README.md).

1. **Audit the [winding proof](../problems/honeycomb/winding.md) and
   [uniform estimate](../problems/honeycomb/rate.md).** Review the
   conditional monomer estimates, root multiplicities, horizontal sign
   bound and extraction of the vertical generating function. The [weighted sum](../problems/honeycomb/paths.md)
   now has two local implementations. Scrutinize the [rate identity](../problems/honeycomb/bridges.md),
   especially the cut selection, the comparison of vacancy weights across
   volumes and summability of the path tails. Review the
   [first-arrival argument](../problems/honeycomb/ascents.md) for
   forgotten deletions. Determine whether retaining short excursions
   after a dip narrows the rate interval. For the entropy itself,
   work on the weight of one-descent cycles. Compare prior
   double-cover work before assessing priority. At height
   30 the current integer proof fails and memory requirements rise.
   Reassess both before any larger runs.
2. **Challenge the moment extension.** Review the [attachment lemma](../problems/honeycomb/inverse.md)
   and the coefficientwise infinite-volume substitution. Verify orders
   49–58 by a distinct route. Keep earlier replays and compare every
   coefficient. Audit the [finite-memory norm criterion](../problems/honeycomb/cycles.md)
   and distinguish bounds on the relaxed and true trees.
3. **Assess significance.** Follow the [literature gaps](../problems/honeycomb/literature.md)
   on star-graph expansions, inverse activities, matching polynomials
   and finite-memory spectra. Seek independent review before attributing
   novelty. External contact and publication require approval.
4. **Improve the algorithms.** Test graph enumeration against strip
   inversion at small orders. Measure the cost of wider residues and
   larger cycle limits. Plan checkpoints and resources before long runs.
   See the [experiment log](../problems/honeycomb/research-log.md).
5. **Test portability.** Compare a second edge-transitive lattice against
   published coefficients, with a separate support bound and its own
   normalization. Share infrastructure only after demonstrating a need.
   Defer unrelated programmes.
