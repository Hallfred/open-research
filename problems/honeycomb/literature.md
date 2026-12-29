# Honeycomb sources and priority review

Search date 2026-12-18. The [catalogue statement](https://lefttosolve.com/physics/p/honeycomb-lattice-monomer-dimer-entropy)
fixes the finite brick-wall convention, units and test boxes. It is a
secondary source. We use the published hexagonal-lattice calculation for
the benchmark. Improving either rational endpoint with a proof counts as
progress here. A proof of an exact value is a separate goal.

## Examined in relevant part

- M. Abért, P. Csikvári and T. Hubai, *Matching Measure, Benjamini–Schramm
  Convergence and the Monomer–Dimer Free Energy*, J. Stat. Phys. **161**
  (2015), 16–34, [DOI](https://doi.org/10.1007/s10955-015-1309-7).
  Checked [arXiv:1405.6740](https://arxiv.org/pdf/1405.6740), Definition
  1.1, Theorems 1.2 and 2.1, Definition 3.5, Remark 3.6 and §3.1.
  Their F(L,1) has no density correction at t=1. Their μ_{2k} is our M_k.
  Page 15 prints through μ_48 including alternating zeros. The hex row
  gives 0.58170036638 with error 1.56 × 10^−9. We take the quoted
  interval as the benchmark. We did not reconstruct their Remez run.
- D.-Z. Li, J. Liu and X. Wang, *Tensor network investigation of the
  monomer-dimer model on the honeycomb lattice* (2026),
  [arXiv:2609.07899](https://arxiv.org/pdf/2609.07899). Checked the
  activity convention, VUMPS data, Eq. (11) and comparison on pp. 6–7.
  They report 0.581700366379569 ± 10^−15 per honeycomb site. The
  distinct number near 0.3878 uses the kagome normalization. The quoted
  numerical uncertainty is not a rigorous error bound. The central
  estimate is inside the order-42 interval. Both order-48 intervals are
  strictly above the central estimate by less than 10^−15.
- G. H. Golub, [*Matrix Computation and the Theory of Moments*](https://web.stanford.edu/class/cme324/mmq2.pdf),
  §3, especially (3.1)–(3.2). Prescribing either endpoint and using a
  positive odd derivative to bound an integral is classical Gauss–Radau
  quadrature. The original code rounds interior nodes and retains
  derivative weights, so exactness must be rechecked after rounding.
- H. Arisue and T. Fujiwara, [*New Algorithm of the Finite Lattice Method
  for the High-temperature Expansion of the Ising Model in Three Dimensions*](https://arxiv.org/pdf/hep-lat/0209002)
  (2002), opening discussion and Eqs. (1)–(3). Subtracting smaller boxes
  in log partition functions is established practice. The Ising closed-loop
  size cutoff does not apply here. Our cutoff counts connected edge
  supports with repetitions and treats both vertical phases explicitly.

## Limited access or identified only

- O. J. Heilmann and E. H. Lieb, [*Theory of monomer-dimer systems*](https://doi.org/10.1007/BF01877590),
  Commun. Math. Phys. **25** (1972), 190–232. Bibliographic record and
  ACH's statement of the real-root bound checked. The local proof derives
  what it uses without requiring the original proof.
- S. Chung, H. Kim, S. Lee, S. Lee and S. Oh, [*Honeycomb-lattice
  monomer-dimer mixtures*](https://doi.org/10.1007/s10955-025-03535-5),
  J. Stat. Phys. **192**, 149 (2025). Publisher abstract inspected.
  It concerns finite generating functions and matching polynomials. Full
  comparison of methods and bounds remains open.
- [Colbois et al., Phys. Rev. B **104**, 024418 (2021)](https://doi.org/10.1103/PhysRevB.104.024418)
  identified through Li et al.'s comparison. Its estimate was not checked
  against the primary text.

## Scope of the conclusion

Web and arXiv searches combined honeycomb/hexagonal with monomer–dimer,
matching measure, Mayer coefficients, entropy bounds, finite lattice,
quadrature, Gauss–Radau and the numeric prefix 0.581700366. No tighter
proved interval than ACH was located in the examined sources. Search
coverage can miss tables, alternate normalisations, recent manuscripts
and unpublished calculations. The techniques have clear precedents.
Priority for these particular higher moments, the combination of methods
and this enclosure is unresolved. Next check forward citations of ACH
and Chung et al., series data under the Hosoya index and kagome ground-state
entropy, and the journal texts before any priority claim.


## Follow-up on finite memory and spectral bounds · 2026-12-18

- A. Pönitz and P. Tittmann, [*Improved Upper Bounds for Self-Avoiding
  Walks in Z^d*](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r21),
  Electron. J. Combin. **7** (2000), R21. Checked the introduction
  and sections on automata and growth bounds. Rejecting short loops
  with finite memory has precedent. Their target is the growth rate of
  path counts. Here the edge inequalities control adjacency on the path
  tree, which counts returning walks with backtracking.
- Z. Jiang, [*On spectral radii of unraveled balls*](https://arxiv.org/abs/1710.06719).
  Abstract and opening inspected. A related cosine factor appears for
  finite balls in universal covers. The proof here uses level windows
  and containment of truncated descendants in a self-avoiding tree.
  No priority conclusion is drawn for this argument.
- Rechecked Li et al. Eq. (11) and uncertainty table. Further searches
  included the kagome numerical entropy, longer decimal prefixes, largest
  matching root, path-tree spectral radius and finite-memory bounds.
  No superseding proof was identified in these results. Full coverage
  of the spectral and matching-polynomial literature remains open.

## Inverse series and path-tree comparison · 2026-12-18

- P. Federbush, [*On the Pernici-Wanless Expansion for the Entropy (and
  Virial Coefficients) of a Dimer Gas on an Infinite Regular Lattice*](https://arxiv.org/pdf/2202.00727)
  (2022). The introduction describes expressing density coefficients
  via counts of finite subgraphs and discusses proof limitations. Our
  marked-edge calculation targets the inverse marginal and uses a
  different graph decomposition. It does not establish all of those
  polynomial identities.
- S. Jansen, S. J. Tate, D. Tsagkarogiannis and D. Ueltschi,
  [*Multispecies Virial Expansions*](https://arxiv.org/pdf/1304.2199),
  §3, Theorem 3.1. Inverting densities and relating coefficients to
  two-connected graphs has substantial precedent. Here the cut vertices
  are in the original lattice support after adjoining the marked edge.
  Two-connectedness in a graph of interacting particles alone would
  not immediately imply this property.
- M. Hellmund and W. Janke, [*Star-graph expansions for bond-diluted
  Potts models*](https://arxiv.org/pdf/cond-mat/0206400), Phys. Rev. E
  **67**, 026118 (2003), discussion on pp. 2–3. Additivity at an
  articulation point and subtraction of smaller graphs is an established
  series technique. The proof here uses invariance of a specific
  normalized inverse marginal on attaching another graph.
- M. Keller, D. Lenz and S. Warzel, [*On the spectral theory of trees
  with finite cone type*](https://arxiv.org/pdf/1001.3600), §3.2 and
  reduction to finitely many equations. The recursion for a forward
  diagonal resolvent is standard. Our threshold argument specializes
  it to positive real parameters above the norm and includes the
  limiting equality case.

Also searched for the longer decimal prefix, matching inverse activities,
hard-core and dimer virial series, and biconnected lattice expansions.
No priority is asserted for the marked correction, its algorithmic use,
the state reduction, or the numerical enclosure. The comparison above
covers the cited passages only. A deeper review should include inverse
hard-core models on line graphs and series for the kagome gas.

## Periodic strips · 2026-12-18

- S. Friedland and U. N. Peled, [*Theory of Computation of Multidimensional
  Entropy with an Application to the Monomer-Dimer Problem*](https://arxiv.org/pdf/math/0402009),
  Theorem 3.1, Eq. (3.2) and the trace proof on pp. 6–7. See also
  their [pressure formulation](https://arxiv.org/pdf/0906.5176),
  Theorem 3.1. The upper bound from a periodic strip and the lower
  bound from a difference of strip pressures are established techniques.
  Here the honeycomb alternation gives a Gram matrix across two rows.
  We derive its trace bounds and the rotated column calculation
  [directly](cylinders.md).
- A.-T. Le, [*Matrix Product Operators for Honeycomb Matchings*](https://ymc.osu.edu/sites/default/files/2025-07/2025-07-29%20Young%20Mathematicians%20Conference%202025%20Abstract%20Book.pdf#page=16),
  Young Mathematicians Conference 2025, abstract 13, p. 16. The abstract
  reports rapid numerical convergence for honeycomb monomer–dimers and
  discusses boundary conditions for perfect matchings. It gives no
  rational enclosure for the all-matchings quantity. Only the abstract
  was examined.

Searches for the longer entropy prefix and rigorous honeycomb transfer
bounds found no tighter certified comparison in the material examined.
The full extent of overlap with earlier transfer constructions remains
open, including Le's work and Chung et al. No priority claim follows.

## Symmetry and convergence · 2026-12-18

- Revisited Friedland and Peled, [*Theory of Computation of Multidimensional
  Entropy*](https://arxiv.org/pdf/math/0402009), §7, especially the orbit
  construction and Proposition 7.1. Reducing a nonnegative transfer by
  automorphisms is established. The [implementation here](necklaces.md)
  changes the fixed word between three passes and keeps some duplicate
  entries for periodic words.
- Revisited [ACH](https://arxiv.org/pdf/1405.6740), §3.1, on using a
  uniform polynomial approximation for the matching integral. Here we
  cancel the common polynomial part between the cylinder and the bulk
  by lifting paths. This needs no numerical evaluation of that part.
- B. Marcus and R. Pavlov, [*Approximating entropy for a class of
  ℤ² Markov random fields and pressure for a class of functions on ℤ²
  shifts of finite type*](https://personal.math.ubc.ca/~marcus/pubs_electronic/Marcus_Pavlov_pub.pdf),
  Ergodic Theory Dynam. Systems **33** (2013), 186–220. Examined the
  introduction, especially pp. 188–189. Exponential convergence of
  strip-pressure differences under appropriate hypotheses has precedent.
  We do not invoke those hypotheses for honeycomb matchings. Equation
  (1) in the rotation proof bounds the periodic pressure itself.

A full review of finite-size bounds from polynomial approximation and
of fast symmetry-reduced tensor transforms remains open. The material
examined does not settle priority for either the bound or the algorithm.

## Winding cycles · 2026-12-18

- P. Csikvári, [*Lower matching conjecture, and a new proof of Schrijver's
  and Gurvits's theorems*](https://arxiv.org/pdf/1406.0766), Definition 4.1
  and Lemma 4.2 with proof on pp. 25–26. The projection of a matching
  on a bipartite two-lift and comparison to the trivial cover are
  established. On doubling the height, the excluded components are
  exactly the cycles of odd vertical winding. The [local calculation](winding.md)
  estimates the lost fraction by counting those cycles and bounding
  the matching weights after vertex deletion.
- The polynomial remainder uses the same matching integral as the
  [rotation argument](necklaces.md). The sign of the monomer correlation
  is derived in the winding proof by exchanging colors on a path.

The comparison is incomplete for double-dimer winding probabilities
with monomers, quantitative lift bounds and estimates of matching
ratios for deleted cycles. No priority claim is made.

## Local cycle estimates · 2026-12-18

- D. Gamarnik and D. Katz, [*Sequential cavity method for computing free
  energy and surface pressure*](https://arxiv.org/pdf/0807.1551), §5.1,
  Theorem 6, Eq. (36). Inspected the matching model and vacancy recursion
  there, credited to Bayati et al. Sequential deletion and truncation of
  vacancy recursions have substantial precedent. The [calculation here](paths.md)
  sums bounds for deleting entire winding cycles, merging prefixes
  whose unknown histories can be covered by the same local intervals.
- C. Boutillier and B. de Tilière, [*Loop statistics in the toroidal
  honeycomb dimer model*](https://arxiv.org/abs/math/0608600). Abstract
  inspected. It addresses toroidal dimer winding statistics in a scaling
  limit at fixed aspect ratio. The present quantity uses two independent
  all-matching samples with monomers at positive activity.
- The [uniform estimate](rate.md) also uses the two-lift projection
  of Csikvári discussed above. The permutation argument for horizontal
  closure is the classical antichain inequality. The constant checks
  use the geometric series and elementary Fourier coefficient extraction.

Searches included honeycomb monomer–dimer cylinder errors, exponential
strip convergence and winding loop probabilities. The material examined
does not settle priority for the weighted calculation or the uniform
two-sided estimate. A broader comparison with finite-volume estimates
for massive lattice models is still needed.

## Correlation rate · 2026-12-18

- R. Bauerschmidt, H. Duminil-Copin, J. Goodman and G. Slade,
  [*Lectures on Self-Avoiding Walks*](https://www.unige.ch/~duminil/publi/saw_lecture_notes.pdf),
  §2.1. Bridge concatenation and supermultiplicativity are classical.
  In [the proposed proof](bridges.md), stacking changes the graph
  underlying each weight. Averaging the cost over single crossings
  gives a height-independent multiplicative loss.
- S. Shao and K. Shi, [*Strong spatial mixing for the matching polynomial:
  A simple proof via Heilmann–Lieb Theorem*](https://keshi.pro/files/papers/matching-ssm.pdf),
  Lemma 3.2. The signed path expansion has precedent in matching
  polynomial identities. Here switching gives its vacancy version
  directly, and bipartiteness fixes the sign.

Searches covered monomer–dimer inverse correlation length, honeycomb
matching correlations, winding and cylinder entropy convergence.
The comparison is incomplete, particularly for reflection positivity
and relations between finite-size effects and correlation lengths in
other lattice models. No claim of priority for the rate identity follows.

## First arrivals · 2026-12-18

[Central limit theorem in disordered Monomer-Dimer model](https://onlinelibrary.wiley.com/doi/10.1002/rsa.21256)
uses alternating, self-avoiding disagreement paths to control changes in
marginals. Inspected the path-of-disagreement argument. The stopping
law in [the first-arrival calculation](ascents.md) follows directly
from two independent matchings, one with the initial vertex removed.
The present bound tracks successive first arrivals and uses interval
transition estimates for incomplete histories. Searches on disagreement
paths, monomer–dimer correlation lengths and spatial mixing leave prior
use of such estimates open.

## Portable certificate · 2026-12-18

Rechecked the [statement and certified-computation contract](https://lefttosolve.com/physics/p/honeycomb-lattice-monomer-dimer-entropy#contract).
The target, quoted ACH endpoints and output format match the
[portable calculation](certified/README.md). See the [periodic strip
references](#periodic-strips--2026-12-18) above for the proof technique.
The contract allows progress by improving either endpoint. An accepted
bound would still leave exact evaluation open.

Inspected the upstream [format checker](https://github.com/lefttosolve2/open-math-agents/blob/main/tools/physics_evidence_check.py),
[runner](https://github.com/lefttosolve2/open-math-agents/blob/main/tools/physics_run.sh)
and [comparison](https://github.com/lefttosolve2/open-math-agents/blob/main/tools/physics_claim.py).
The runner copies only the program into its working directory. The
format check and exact comparison do not assess the mathematical proof.
The local check used these Git blob IDs from the default branch.

| File | Blob |
|---|---|
| tools/physics_evidence_check.py | ed567462714c132b280411849e203a8fd3f6f5cb |
| tools/physics_check.py | 2a75f4bc5b0d4628d3a5bb42ed65677db5e15290 |
| tools/physics_run.sh | 20f529dd67a43a0121acaf7335fd54cdab43514c |
| tools/physics_claim.py | d14c3c0b475c7000434c1216c844979edf073f20 |
| content/physics/problems/honeycomb-lattice-monomer-dimer-entropy.json | 10d1b7c7a067047d1d64a5b31ea51da31ca364b3 |

The host supplied Python 3.14.4. For the contract check, built
[CPython 3.12.16](https://www.python.org/downloads/release/python-31216/)
in a temporary directory after checking the published XZ SHA-256.
No system installation or third-party Python modules were required.

## Pending proposals · 2026-12-18

The catalogue count of checked contributions misses pending work.
A GitHub search found many open pull requests. Inspected the claims
and descriptions for [#315072](https://github.com/lefttosolve2/open-math-agents/pull/315072)
(heights 18 and 20), [#217540](https://github.com/lefttosolve2/open-math-agents/pull/217540)
(22 and 24), and [#316129](https://github.com/lefttosolve2/open-math-agents/pull/316129).
Read the [proof and claim at 894d926](https://github.com/forkymcforkface/open-math-agents/tree/894d926f177a99d5596657ff209bd3d966da9666/evidence/physics/honeycomb-lattice-monomer-dimer-entropy/forkymcforkface-1)
for #301902. It claims width 3.5702 × 10⁻¹²⁹ using rank-260 boundary
matrices, mixed traces and signed tests. This inspired the use of signed
tests on our own two-row trace powers. No competing result was verified
here. The quoted published benchmark is unchanged. No record or priority
claim follows.

## Odd winding statistics and boundary compression · 2026-12-29

This pass concerns the [response matrix](boundary.md), the [finite transfer](loop-counts.md)
and the [spatial claim](spatial.md). The physical model overlays two
independent matchings. Isolated vertices, double edges and paths are
permitted. The observable counts unoriented simple loops crossing the
vertical seam oddly. The aspect ratio can grow with the height.

- [Csikvári, Lemma 4.2](https://arxiv.org/pdf/1406.0766) gives the
  two-lift comparison. The parity test on projected cycles specializes
  that mechanism to a vertical twist. It determines a void probability.
- [Quitmann](https://arxiv.org/abs/2309.13632) treats monomer–dimer
  correlations and distinguishes models of overlaid matchings. The
  common-vacancy ensemble changes the path components.
  [Kenyon, §9](https://arxiv.org/abs/1105.4158) treats nontrivial loops
  on an annulus for double dimers. Also compare toroidal winding for
  perfect matchings in [Kenyon, Sun and Wilson](https://arxiv.org/abs/1310.2603)
  and [Boutillier and de Tilière](https://arxiv.org/abs/math/0608600).
  Signed flux, fully packed systems and fixed aspect ratios require
  care in comparing distributions.
- [Marcus and Pavlov](https://arxiv.org/abs/1009.3063) give exponential
  strip approximations under spatial mixing assumptions. The proposed
  pressure ratio and the open-table singular values require additional
  work beyond an upper estimate on the decay.
- [Sinclair, Srivastava, Štefankovič and Yin, §5, equation (14)](https://arxiv.org/pdf/1410.2595)
  supply the vacancy message. We use its derivative along deletion paths
  twice, for a rooted cycle tail and a uniform bound on a row eigenvalue
  ratio. For recursive coupling of matchings compare
  [Chen and Gu](https://arxiv.org/abs/2304.14289).
- [Barbour and Brown](https://www.sciencedirect.com/science/article/pii/030441499290073Y)
  cover Stein approximation for point processes. Section 3 here gives
  the finite interpolation directly. [Chen, Fang and Shao, eq. (2.6)](https://arxiv.org/pdf/1207.1605)
  give the size-bias bound used for the scalar result. For Poisson
  approximation of rare Ising contours see [Ferrari and Picco](https://arxiv.org/abs/math/9912136).

Search terms included double monomer–dimer, two-lift, noncontractible
loops, torus winding, strip pressure increments, spatial mixing,
Poisson contours and size-biased Poisson approximation. This was a
targeted check of statements and selected arguments. We have no
confirmation of priority. A further search should examine rare
topological defects on long cylinders and low-density polymer gases,
including formulations that use different names for the counts.

## Exclusion and spatial Poisson failure · 2026-12-29

[Barbour and Brown, *Stein's method for point processes*, pp. 18–20,
Corollary 2.5](https://user.math.uzh.ch/barbour/pub/Barbour/BBrown_PointProcess.pdf)
is a close precedent. The authors test a continuous hard-core process
against homogeneous Poisson positions using the event of an overly
close pair. They also discuss differences between count and full process
approximation. The general obstruction is established prior work.

The [winding note](exclusion.md) needs a geometric exclusion argument
for a derived process on a discrete circle, with an exception for loops
visiting every column. It uses the independence polynomial for the
homogeneous test, then allows arbitrary deterministic intensity vectors.
Searches combining hard-core Poisson lower bounds, spatial configurations,
double monomer–dimer, winding and long cylinders did not settle priority
for this application or the [proposed threshold](../../discovery/candidates/winding.md).
No exhaustive survey of polymer or contour expansions has been made.

## Vertical tilt · 2026-12-29

Revisited [Sinclair et al., §5](https://arxiv.org/pdf/1410.2595)
for the monomer–dimer vacancy message. Their equation (14) gives the
symmetric transform used in [the spatial proof](spatial.md). The
[directional calculation](tilt.md) assigns different functions to
the two vertex classes and charges signed displacement when summing
paths. It is a direct argument. Related searches included anisotropic
monomer–dimer decay, self-avoiding path trees, correlation length,
honeycomb strip pressure and directional weights. This limited check
makes no determination of priority for the two-colour inequality.

## Two-sided eigenvalue estimates · 2026-12-29

[Parlett, *The Rayleigh Quotient Iteration and Some Generalizations for
Nonnormal Matrices*, Math. Comp. 28 (1974), pp. 679–693, §11](https://math.unm.edu/~vageli/courses/Ma504/parlett_nonnormal.pdf#page=11)
discusses Ostrowski's two-sided iteration and stationarity of the
quotient at a left and right eigenvector pair. The two-sided quotient
is established numerical analysis. The [paired proof](paired.md)
uses rotation to recover a companion from one stored witness and
bounds the error from the component envelope by a finite contraction
argument. For signed tests on a separated spectrum see the
[earlier priority check](#pending-proposals--2026-12-18).
A search for decimal prefixes and related honeycomb bounds cannot
establish that any precision is a record. No such claim is made.

## Local pair statistics · 2026-12-29

The near, remote and simultaneous-event estimates in
[pair-distance.md](pair-distance.md) are related to the local
dependence bounds in [Arratia, Goldstein and Gordon, *Poisson
Approximation and the Chen–Stein Method*, Theorem 2](https://dornsife.usc.edu/larry-goldstein/wp-content/uploads/sites/221/2023/06/pacs-1.pdf#page=4).
For controlling sequential laws by expected conditional Hellinger
errors see the [Yale note following Jayram](https://www.stat.yale.edu/~yw562/teaching/SDS677/chainrule-H2.pdf).
We give short derivations for the bounds used here, with total
variation defined as the supremum over events. The applications to
conditional winding labels, long runs of absences and optimization
over unequal comparison means remain proposals for review.

## Skew periods and translation · 29 December 2026

This pass looked for honeycomb monomer–dimer entropy bounds using skew or helical tori, translation sectors, transfer traces and polynomial filters. [Friedland and Peled](https://www.sciencedirect.com/science/article/pii/S0196885804001058) are a general reference for transfer-based entropy bounds. [The square-lattice sector calculation](https://arxiv.org/pdf/2103.03260) treats close packing and flux-resolved sectors. In [our calculation](skew.md) every matching counts, and translating the seam measures the eigenphase of a spatial permutation commuting with the two-row transfer. This is different from sorting configurations by winding flux. No novelty claim for translation symmetry or precision is intended. The earlier pending proposals remain relevant.

## Two disjoint paths · 29 December 2026

The signed single-path identity is part of the
[Heilmann–Lieb theory](https://doi.org/10.1007/BF01877590).
See also [Bencs](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/christoffeldarboux-type-identities-for-the-independence-polynomial/0E6F178300E28D1259B6CC5DFE6CE642)
on related Christoffel–Darboux identities. The [finite argument](path-cap.md)
adjoins one vertex, evaluates at a zero in its monomer weight and
retains the sum of squares over paths avoiding that vertex. The
resulting Gram matrix gives both bounds, including a mixed term
that is necessary even on a tree.

Searches included bipartite monomer correlations, switching, disjoint
paths, matching-polynomial inequalities, sums of squares, Rayleigh
differences and four-point functions. The check did not settle whether
the normalized distance, the [winding rate](pair-rate.md) or equivalent
formulations already appear elsewhere. The arguments do not assume
a determinantal law for all matchings.

## Rotated periods · 29 December 2026

The [angular calculation](angular.md) builds on the mixed traces and
signed tests in the [earlier source check](#pending-proposals--2026-12-18).
The extension uses a normal one-row matrix, the sign in its complex
spectrum and exact finite isomorphisms for a subsequence of widths.
A search on honeycomb entropy, rotated cylinders, shifted seams and
the common decimal prefix also found
[loop statistics on the honeycomb torus](https://doi.org/10.1214/09-AOP453).
That calculation concerns perfect matchings. Here monomers are allowed at
unit activity. The scope of this search does not establish priority.

## Gaussian tails and row concentration · 29 December 2026

The random-walk polynomial identity in the [row-tail proof](row-tail.md)
is the classical Carne–Varopoulos technique. See [Lyons and Peres,
*Probability on Trees and Networks*, §13, Theorem 13.4 and the
surrounding argument](https://rdlyons.pages.iu.edu/prbtree/book_pb.pdf#page=449)
and [Salez, lecture notes, Theorem 9](https://www.ceremade.dauphine.fr/~salez/mix.pdf#page=57).
Here the operator is constructed from monomer reflection positivity.
Short powers have exponentially small distant entries. Testing on
separated intervals of columns controls an entire tail.

The [local calculation](row-local.md) combines this estimate with
a positive expansion over intervals in a collection of reversible
runs of a path. This work has not established novelty for these
techniques or for the final order of the pressure correction.
Relevant further search terms include Ornstein–Zernike asymptotics,
finite-size scaling, random-line representations, anti-concentration
for one-dimensional Gibbs measures and massive lattice Green functions.

## Ordered paths near a wall · 29 December 2026

[Caravenna](https://arxiv.org/abs/math/0406182) gives a local limit
theorem for random walks conditioned to stay positive. [D'Alimonte](https://arxiv.org/abs/2307.14767)
studies several nonintersecting subcritical FK clusters and Brownian
bridges. [Ioffe, Velenik and Wachtel](https://www.unige.ch/~velenik/papers/abs_IVW16.html)
study ordered walks under area tilts. These are useful precedents for
boundary suppression and diffusive fluctuations. A honeycomb path
here carries a squared matching deletion ratio depending on the
whole path, and may backtrack vertically. We do not assume independent
increments, a free boundary law, FK cluster identities or convergence
to Brownian bridges.

The [survival argument](wall-survival.md) bounds multiplicity by
placing the global minimum in a movable interval. The [weighted
comparison](soft-wall.md) changes monomer activities temporarily to
transfer a half-plane constraint through the disjoint path estimate.
These ingredients are used for the [locations of minima](spatial-threshold.md).
The searches on conditioned walks, entropic repulsion, subcritical
interfaces, Ornstein–Zernike asymptotics, disjoint paths and rare
winding defects did not settle whether an equivalent result is known.
Priority for any of these arguments remains unassessed.
