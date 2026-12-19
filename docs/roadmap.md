# Research priorities

## EV scheduling

The [active pilot](../problems/ev/README.md) has a proposed general
solution for a common start. The first adversarial review led to a
more explicit [proof](../problems/ev/proof.md) and a proposed
[least notice calendar](../problems/ev/notice.md). Prioritize independent
review of the filler lemma, decision timing and the flow argument.
For the [inverse problem](../problems/ev/inverse.md), check the forced
partner deadlines and the [demand adjustment lemma](../problems/ev/compression.md).
The [second arithmetic replay](../problems/ev/four-smt.md) checks
the four-entry result with Z3 and a separate projection algorithm.
Prioritize independent mathematical review of the alternative-partner
argument and the reduced cover. The [five-entry family](../problems/ev/five.md)
breaks the q+3 pattern. Review the direct forced-demand proof and
the [exchange lemma](../problems/ev/exchange.md) giving M(5) = 9.
Seek a direct proof of the exchange and test its scope at six entries.
Check whether three requirements can exhibit a decrease in minimum
fleet size as the horizon grows. Four suffice.
See the [EV research log](../problems/ev/research-log.md)
for priorities and the [literature comparison](../problems/ev/literature.md)
for the earlier two-load example.

## Honeycomb programme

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
