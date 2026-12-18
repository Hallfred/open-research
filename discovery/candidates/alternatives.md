# Seven further opportunities · 18 December 2026

Each is an independently proposed extension. Ranks reflect the cost of the
first decisive test, the apparent overlap with other work and the value of
a partial result. Estimates are for small pilots on one workstation.

## 4. Discrete mathematics · Delay on a narrow grid

On the semi-infinite square grid strip of width w, start with one blue
corner. In simultaneous rounds each blue u independently attempts to color
each white neighbor with probability (1 + number of blue neighbors of u)
divided by deg(u), using the pre-round state. Blue is permanent. Let Tₙ
be the first round all sites through column n are blue, counting columns
from 1. **Find the limiting law of Tₙ−(n−1) for w = 3 and an algorithm
with certified tail error for any fixed w.** This measures the startup
delay hidden by linear speed.

[Hu and Sun](https://arxiv.org/abs/2010.12343) give order bounds for
rectangular grids. [Chan et al.](https://arxiv.org/abs/1906.11083) give an
exact Markov-chain formula for finite graphs. [Behague, Marbach and Pralat](https://arxiv.org/pdf/2012.00216)
analyze grids and hypercubes. [Jelassi, Portier and Sarkar](https://arxiv.org/abs/2512.01429)
address general expected times and throttling. The seed, infinite continuation
and additive distribution matter here.

Once the entire prefix is blue its outer column forces the next in at
most one step. Thus the delay is a decreasing (weakly) integer sequence
bounded below by w−1 via distance, above by T₁. This already gives a
limit. Sequential vertical attempts bound T₁ from above
by a sum of w−1 geometric waiting times with success probability 1/4. Condition on T₁ ≤ K. The lead beyond the full prefix
is then at most K, and stays bounded. Track its exact color masks in a
finite absorbing-class calculation, including the increase in prefix
length at each step. Recurrent classes cannot contain delay drops.
The main cost is exponential in wK. Seek a sharper bound by detecting
earlier local coalescence. Compare with finite cones of dependence for
small n, preserving the degree at the right edge. Width one has delay
zero. A finite-state expression for a truncated law is the first output.
Estimate 2–4 days, 1 CPU-hour and 2 GiB. Reassess if width three needs
unmanageable state counts or a known grid result already gives this law.

## 5. Energy · Which weather shocks determine storage size?

Fix a single cyclic year of T hourly net surpluses, one store of capacity
E MWh, constant hourly retention 0 < ρ ≤ 1, fixed charge and discharge
efficiencies and power caps. For net surplus p in MW set
g(p) = ηc min(p,Pc) for p ≥ 0 and g(p) = p/ηd otherwise, in MWh for
one hour. Reject deficits beyond Pd. Curtailment is free. Up to B distinct
hours may each suffer one prescribed downward shock. The same shocked
year repeats. **Find the least E allowing a periodic dispatch for each
realization, or certify impossibility, in near-linear time independent of
B except logarithms.** Starting charge may depend on the whole realization.
This is a planning model with scenario recourse.

[Ruhnau and Qvist](https://doi.org/10.1088/1748-9326/ac4dc8) show why
losses and charging limits change the critical period. Compare the
[reservoir sequent-peak equivalence](https://www.sciencedirect.com/science/article/pii/0022169486901460)
and [robust storage sizing](https://www.mdpi.com/1996-1073/13/3/512).
The intended contribution is a compact worst-case witness and complexity
bound. Check robust inventory and range-query literature first.

Unroll sₜ = min(E,ρsₜ₋₁ + gₜ) and require nonnegative charge.
On an interval (i,j] divide by ρ^j. Starting full gives the test
E ρ^(−i) + Σ ρ^(−t)gₜ ≥ 0. On an entire rotation also require
Σ ρ^(−t)gₜ ≥ 0 by periodicity. Prove sufficiency by taking the minimum
over last saturations and the uncapped periodic solution, treating ρ = 1
separately. Each interval of length at most T contains distinct hours.
Deduct its B largest discounted losses, or all if shorter. On a doubled
year the top-B sum is submodular in the set of hours. For a fixed trial E
this gives a Monge inequality for the slack on overlapping intervals.
Test monotone minimization with range order statistics, then address exact
minimum E versus feasibility, precision and bit growth. A slow exact
interval oracle is useful independently. Compare all small shock sets with
rational dispatch LPs, including spill, losses and wraparound. Estimate
3–5 days, 1 CPU-hour and 1 GiB. Drop the speed claim if it only counts
unit-cost arithmetic on exponentially precise inputs.

## 6. Certified numerics · Nearly singular integrals with two close roots

For a regular injective complex polynomial panel z(t), t in [−1,1],
a polynomial density f and target w off the panel, enclose the complex
integral of f(t) z'(t)/(z(t)−w). **Give an absolute error certificate
uniform in the separation of two nearby preimages**, with a fixed
positive lower bound on their distance from the integration interval
and bounded degrees and coefficients. Track dependence on the distance
to the interval separately. This would help distinguish close evaluation
from ill-conditioning of individual polynomial roots.

[Af Klinteberg and Barnett, Fig. 4 and §3](https://arxiv.org/pdf/1910.09899)
discuss competing roots. [The 2026 stabilization paper](https://doi.org/10.1007/s10543-026-01132-w)
addresses cancellation using translated bases. See also the authors'
[linequad](https://github.com/ludvigak/linequad) and
[TrapzSSQ](https://github.com/ludvigak/TrapzSSQ.jl) implementations.

Use root-count contours to enclose the two-root factor as a unit.
Exploit the logarithmic derivative, for which a double root has residue
two. Integrate the cluster contribution by symmetric Taylor expansion of
the Cauchy transform of f about the cluster center, with a disk remainder
when the cluster fits. Compare against directly subdivided interval
quadrature and analytic straight-panel logarithms with continuous argument.
First deliver a validated switch criterion. Compare the cost against
ordinary analytic quadrature, which already avoids root separation at
fixed distance. Stop if no improvement survives a shrinking target gap.
Estimate 3–5 days, 1 CPU-hour and 1 GiB.

## 7. Statistical mechanics · Bias response after an Ising quench

On the infinite two-row square ladder give each spin an independent
rate-one clock and update it to the majority of its three neighbors.
Initially spins are independent with plus probability p. Write F(p) for
the probability that a specified spin never flips. **Determine the sign
of F''(1/2) with a two-sided computable truncation bound.** This quantifies
how a weak preparation bias changes the fraction frozen from the start.
By spin reversal the first derivative vanishes.

[Newman and Stein, pp. 4–6](https://arxiv.org/pdf/cond-mat/9904208)
use frozen squares to study blocking and relaxation. The
[voter ladder](https://arxiv.org/abs/cond-mat/0501754) uses a different
update rule. Check subsequent work on fixation and exit probabilities
for actual overlap.

Scan disjoint squares outward on both sides. A monochromatic square is
stable and has probability p⁴+(1−p)⁴ ≥ 1/8. Partition by the nearest such
barriers. At fixed barriers each flip strictly lowers the finite interaction
energy. Average over the uniformly chosen next unstable spin, marking
whether the target ever flips. Differentiate initial configuration weights,
including barrier probabilities, and sum the geometric tail with a quadratic
length factor on a neighborhood of 1/2. Brute force on long intervals is
unlikely to work. First test whether response bounds conditional on short
patterns or additional frozen sets make the error useful. Compare exact
absorbing probabilities to clock simulation and check p ↔ 1−p. A proof
of analyticity with explicit bounds is an intermediate result. Estimate
3–5 days, 2 CPU-hours and 2 GiB. Risk is exponential state growth.

## 8. Discrete mathematics · Skew of random greedy independent sets

Visit the vertices of a finite simple cubic graph in uniform random order,
accepting each if no neighbor was accepted. Let X be the final count.
**As girth tends to infinity, determine the universal limit of
E[(X−EX)³]/|V| and certify its sign or vanishing.** This asks which
side of the mean is favored by the first asymmetric correction to a
Gaussian approximation. It makes no claim of an Edgeworth expansion.

[Penrose and Sudbury](https://arxiv.org/pdf/math/0503519) give pair
correlations on trees. [Krivelevich et al.](https://doi.org/10.1002/rsa.21200)
study local limits. [Shaikh's preprint](https://arxiv.org/abs/2609.14826)
addresses variance bounds for triangle-free graphs. The numerical sign
of the third cumulant, with an effective girth error, is the distinction.

Sum joint cumulants over ordered triples including repeated indices.
For large diameter R isolate one vertex at distance at least R/2 from
the other two, truncate all three influence balls at less than R/4,
and use independence to kill the truncated cumulant. Factorial decay
of ordered priority paths beats the exponential number of triples.
For the remaining tree triples condition on priorities along the three
branches from their median, integrating away side trees. Check by complete
permutations on short paths and stars, including coincident indices.
First output a uniform girth bound. Seek sharper branch recursions if
absolute tails swamp the sign. Estimate 4–7 days, 3 CPU-hours and 2 GiB.

## 9. Certified numerics · Gaussian persistence under alternating thresholds

Let X be stationary standard Gaussian AR(1) with coefficient ρ = 4/5
and innovation variance 1−ρ². Impose thresholds a and −a on alternating
steps. Let λ(a) be the limiting nth root of survival through n steps.
**Enclose the quadratic penalty −(log λ)''(0) to absolute width 10⁻⁵
and give a validated remainder for |a| ≤ 1/10.** The application is
sensitivity of sampled persistence to a periodic offset. The numerical
target is proposed here.

[Aurzada and Kettner](https://arxiv.org/abs/1810.09861) study zero-level
persistence via perturbation in ρ. [Discrete sampling work](https://arxiv.org/abs/cond-mat/0306101)
also studies crossings. Alternating thresholds differ from requiring
alternating signs. Compare seasonal boundary-crossing algorithms first.

Let M be the reversible Gaussian transition on Gaussian L² and Pₐ the
projection onto x ≥ a. The two-step operator is K K* with K = Pₐ M P₋ₐ.
Justify the one-step rate as the top singular value by positivity and
compactness. In Hermite coordinates the omitted operator norm after
degrees 0 through m is at most |ρ|^(m+1). This controls values alone.
Use translated half-lines and Gaussian kernel derivative bounds for
sensitivity, then a verified spectral gap and resolvent remainder.
Check ρ = 0 against independent Gaussian tail products and verify evenness.
A uniform value enclosure is the fallback. Estimate 4–7 days, 2 CPU-hours
and 2 GiB. Drop the derivative target if the gap remains unresolved.

## 10. Energy and graph theory · Can uncertain line data reverse a flow response?

Use a connected graph in the lossless linear DC approximation. For a unit
transfer between specified buses s,t, each positive line susceptance is
independently in a rational interval. **On networks built by joining
a two-terminal series-parallel graph and one extra edge between existing vertices, determine
whether the signed response on a monitored edge has a fixed strict sign
throughout the box in polynomial time, or establish hardness.** Fix the
orientation, allow arbitrary transfer and monitoring locations, and supply
the decomposition of the series-parallel base graph. A zero response fails
the strict test. The quantity is a dimensionless ratio of line MW to
transfer MW. It concerns a model sensitivity, with no outage or safety
guarantee.

[Kaiser and Witthaut](https://doi.org/10.1103/PhysRevResearch.3.023161)
use weighted trees for line response. [Understanding Braess' paradox](https://doi.org/10.1038/s41467-022-32917-6)
studies prediction from topology. [Variable susceptance models](https://doi.org/10.1049/gtd2.12348)
are an adjacent optimization literature. Check interval resistor networks
and robust sign determination before scaling.

The signed sum of tree weights for s–t paths crossing the edge, divided
by total tree weight, gives the response. The denominator is positive.
The numerator is multi-affine, so corner tests are exact but exponential.
Reduce unmarked subgraphs to conductance intervals. For marked blocks
keep joint boundary responses, since separate extrema can be incompatible.
Start with one Wheatstone bridge and chains of diamonds. Cross-check by
exact grounded Laplacian solves at every small corner, reversing orientations
and testing symmetric zeros. A polynomial criterion for a single bridge
family would be useful. Estimate 3–6 days, 1 CPU-hour and 1 GiB. Risk is
that the joint response description grows exponentially.
