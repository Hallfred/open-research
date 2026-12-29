# Thermal memory research log

## 2026-12-29 · Freeze the physical question

The owner asked to pursue thermal memory after honeycomb entropy. The [three-part problem](README.md) retains the fixed-end quartic chain and the two preparations in the project plan of 29 December. The formulation was fixed before the calculations. Work is on a separate research branch based on the current main revision with the EV review intact. Derivations and implementations are AI-assisted.

The first possible pitfall is giving a kinetic preparation a Gaussian momentum of variance $T$. This supplies only $T/2$ mean energy. The target is $e(T)$, which is at least $3T/4$. The second is assigning half rather than all of each fixed wall bond. The test now checks the finite partition function against a direct weighted sum for unequal site temperatures.

## 2026-12-29 · Choose an observable before simulation

The mean energy profile is deliberately identical in the two limits. A much more sensitive test is the variance of energy in a growing block. The [candidate proof](static.md) combines a scaled virial identity with the Brascamp–Lieb inequality. Leading homogeneous pressure alone would not control fluctuations of small blocks. The argument keeps endpoint factors in products of slowly varying kernels and permits a fixed number of shrinking temperature jumps.

Local replay used Python 3.12.14 and NumPy 2.3.5. Three static tests passed. The analytic derivative of the discretized eigenvalue agreed with an independent difference estimate, and a block tilt showed the expected decrease of finite-size error. The exploratory output is recorded in [results](results.md). The repository honeycomb baseline had already passed during this session. It does not check this new project.

## 2026-12-29 · Bound the continuum error

Repeating the Gauss–Legendre computation cannot detect every systematic bias. The [second method](certificate.md) uses a continuum trial, integer trapezoidal bounds on three moments and a norm, and a complex disk in inverse temperature. The first derivative needs an extremely small step to narrow the second-derivative error as well, so no floating point logs are used. An independent AI review checked the inequalities and flagged the link from pressure derivatives to the fixed-end cumulants. The derivation now links to the endpoint argument.

Six certificate tests check the analytic error budget, exponentials, the dense matrix reduction, parameter rejection, a uniform spectral gap on the whole allowed temperature range and the twelve cells. A separate finer trial with mesh $1/44$ and step $10^{-14}$ gave overlapping bounds.

## 2026-12-29 · Control both ends and every interior cut

A bound based only on conservation of total energy allows all $O(N)$ energy to sit at one site. The [local proof](local.md) uses exponential weights and one-sided martingale bounds for incoming heat. An upper bound on bath input alone does not control loss of energy. The endpoint weighted sum also yields a lower bound. Averaging absolute current over a short interval then comparing nearby cuts by conservation gives simultaneous control of all partial sums. This covers the singular kinetic law.

Direct differentiation with rational data, including the two-site chain, checks the conservation signs. The residual obstacle is that a worst-case flux may move more than a fluctuation over a long time. The next test should ignore arbitrary changes of energy generated near a cut.

## 2026-12-29 · Recover the preparation from a single snapshot

The first rule used raw energy differences between adjacent blocks. A smooth temperature trend can dominate these differences. Order-$r$ normalized differences remove the first $r-1$ orders and leave a controlled remainder. The [variance bound](static.md) also gives $v_G/e^2\le4/3$, so the score can use the midpoint $5/3$ against the kinetic ratio $2$.

Bounding every K flux perturbatively would require a block larger than the square of the propagation length. Conditioning on the initial momenta around the cuts changes the problem. Their contribution may be arbitrarily large, but only the projection onto one direction can lower the observed sum of squares. The [candidate proof](snapshot.md) keeps that loss small without assuming independent positive-time blocks.

For varying Gibbs data we first tried replacing every interval by a constant-temperature sample. The density cost grew like the cube of the interval length divided by $N^2$. The stronger [comparison](gibbs-patches.md) monitors the change in log density along a frozen interval's own Hamiltonian motion. The instantaneous drift has a conditional Gaussian law at time zero. Volume preservation transports a tail bound until a prescribed stopping threshold. A nominal chain without baths separates the comparison near the walls from the interior estimates.

Eleven focused checks passed, including direct rational differentiation of the log density on frozen intervals, polynomial cancellation through order 10, test cases for the sign of the score and rational checks of the exponents. They do not verify the probability limits or estimate the sample sizes needed.

## 2026-12-29 · Stress-test the asymptotic decision rule

The [first finite-size experiment](trial.md) followed 128 realizations per preparation at $N=2048$ under two coupled discretizations. At time zero the four-site rule got 128/128 Gibbs cases right and only 47/128 kinetic cases right. The leading explanation can be computed exactly. The local squared mean overestimates $\mu^2$, reversing the expected kinetic score for blocks shorter than five sites. The time and length table records all first-run results. Later failures need a separate dynamical explanation.

Before drawing the next samples we fixed a correction using a product of two block means, a flat-temperature pooling comparison, seed, schedule and primary contrasts. The [holdout program](experiments/holdout.py) will evaluate all three rules on each draw. The pilot and holdout both concern preparation testing. Neither is a stationary transport experiment.

## 2026-12-29 · Open the reserved sample

The protocol was fixed in commit `c158c22`. On the new seed the product correction worked at initialization, but shorter blocks became unreliable as soon as there was appreciable heat exchange. The [full comparison](trial.md#reserved-run) reports both error directions, including a one-count change under integrator refinement. The flat pooled rule performed better for kinetic samples in this study and has a direct proof by projecting off the constant vector and the unknown flux shift. Its stronger prior knowledge matters. The results give no basis for choosing a length adaptively after seeing the labels.

Five local trial tests checked the quadrature path probabilities, the force, paired bath normals, the endpoint heat convention and independent formulas for the three decisions.

## 2026-12-29 · Cross the time-scale gap with an information bound

A propagation argument whose cost grows faster than distance cannot be extrapolated to $N^2t$. Instead hold the dynamics and baths fixed and vary only the initial profile. From K, even the complete velocity vector has limited ability to distinguish nearby profiles. Any subsequent measurement inherits this limitation. The first proof integrated a response inequality against a prior. A direct comparison of two distribution-function values now also excludes an overly narrow Gaussian limit without assuming convergence of variances.

Parameterizing the input by energy makes its derivative exactly the test sine. The first version controlled the change of the macroscopic response by an $H^{-1}$ estimate of order $\sqrt t$. The [current proof](information.md) uses a backward parabolic equation to give an exponential lower barrier under any continuous strictly positive conductivity. The constants work on a stated parameter range without numerical equilibrium data. Four checks cover the margins, density differentiation, normal likelihood distance and discrete sine eigenmode.

A related [randomized pattern test](patterns.md) gives a different unconditional separation. The profile now varies with system size, and the evaluator knows the imposed signs. This gives no passive guarantee at a single fixed flat temperature. A natural stronger test of the information result is a covariance law that evolves the initial excess instead of dropping it at positive time.

## 2026-12-29 · Taper the block edges

The sharp cut estimate needed a bound on individual currents integrated over time. A slowly weighted observable instead involves many current terms at once. At time zero their sum is conditionally Gaussian given the positions under G. Monitoring the full nominal chain's log density on a stopped path is enough to control the sum. Under K, narrow transition regions preserve most of the initial independent interior. The [resulting extension](smooth.md) reaches powers approaching $3/4$ for unknown smooth profiles. For any fixed Lipschitz profile a single plateau test already has separated characteristic functions over the full $o(N^{3/4})$ window.

A proposed factorization of the entire K fluctuation field is conditional on existence and regularity of a subsequential limit. The proof uses staircase approximations with gradients confined to sets of small measure. We have no tightness proof on this longer scale. The original numerical experiment used sharp blocks. Taper tests check the ramp endpoints, unchanged group means and cancellation across blocks.

## 2026-12-29 · Two bounds on the stationary response

The [stationary proof](stationary.md) starts with the known direction of heat flow. The finite Fisher information identity needs care at density zeros and infinity. The argument uses separate density and energy cutoffs. Projecting the score against the part of the force left after conditioning on the endpoint position sharpens the contact-only resistance estimate. A compactness argument at high energy controls variation in the two bath parameters at fixed size.

The [lower bound](conductance.md) propagates an integration-by-parts identity across the chain by commutators. Estimating every term separately costs a factor of order $N^{O(N)}$. For quadratic forces they telescope. An independent exact solve of the harmonic covariance equations passed for 12 length/friction combinations, with equality of the trial bound at two sites. In the quartic two-site chain a curvature-weighted test cancels a denominator. Averaging the two orientations before Cauchy–Schwarz gives a stronger explicit floor. Five stationary tests passed, including the polynomial majorant and the transformed two-site potential. No derivative at equal bath temperatures is assumed.

## 2026-12-29 · Harmonic control and review

An independent AI review caught a spurious constant in the intermediate formula for $P_jF_{j+1}$ in [the conductance proof](conductance.md). A momentum derivative annihilates a force depending only on position. The terminal derivative had already killed that constant, so the final recursion was unaffected. The review also prompted an explicit continuity argument for the variance function in the [first-sine test](information.md).

The [quadratic comparison](harmonic.md) writes the initial covariance difference as a time derivative plus a remainder bounded in trace norm. This avoids a time factor in the mean estimate. Motion of the centered field is controlled by a separate Gaussian increment argument. The [stationary solution](harmonic-current.md) was derived by recognizing a second-order recurrence in small rational covariance systems, then checking all boundary equations. Fifteen independent exact systems match the predicted cross and momentum covariances. Fourteen floating point examples check the matrix identities up to times $N^3$. Neither argument proves a conductivity for the quartic chain.
