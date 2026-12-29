# Thermal memory sources and model comparisons

**Search date · 29 December 2026.** Targeted source review. A status label in a catalogue is a lead, and a failed search for an identical theorem gives no priority guarantee.

## The heat-conduction question

- [Bonetto, Lebowitz and Rey-Bellet, *Fourier's Law: A Challenge to Theorists*](https://doi.org/10.1142/9781848160224_0008) gives the broader motivation for deriving a macroscopic law from microscopic dynamics.
- [AIM problem 228 at the checked revision](https://github.com/MColbrook/AIM/blob/6a6d38b421740201df117e607c6d61630beb0a4d/problems/228-anharmonic-chain-fourier-law.md) specifies the same pins, bonds and fixed ends with baths 2 and 1 at unit friction. Its open label is dated 13 September 2026. The joint stationary, transient and preparation requirements here are a proposed extension.
- [Cuneo, Eckmann, Hairer and Rey-Bellet, *Non-Equilibrium Steady States for Networks of Oscillators*](https://arxiv.org/pdf/1712.09413), conditions C1–C5 and Theorem 2.13. Incorporate the wall bonds into doubled endpoint pins. Starting from an endpoint, the path graph satisfies the controllability rule. The second derivative $1+3r^2$ never vanishes. The coercive leading quartics have injective bond force $r^3$ and equal growth degrees. The theorem supplies fixed-size existence, uniqueness, smooth density, exponential moments and fixed-size convergence. A small exponential weight below $1/4$ is also integrable under each preparation, including the singular K law. The convergence constants may depend on size. Taking a long-time limit first cannot justify a diffusive-time limit.
- [Lu, *Log-Sobolev inequalities for boundary-driven anharmonic chains*](https://arxiv.org/pdf/2607.13953), assumptions in §2 and Theorem 2.6. The weak perturbation and quantitative regularity assumptions matter. The present quartic has unbounded Hessian. The kinetic initial law is supported on $q=0$ and has infinite relative entropy against a smooth full-dimensional law.

## Static tools

- [Mendl and Bornemann, *Efficient numerical evaluation of thermodynamic quantities on infinite (semi-)classical chains*](https://arxiv.org/pdf/2006.13587), §§2.2–2.3, treats positive transfer kernels and quadrature. The homogeneous kernel method is established. Here we also compare products with changing temperatures and localized perturbations.
- [Carlen, Cordero-Erausquin and Lieb](https://arxiv.org/pdf/1106.0709), equation (1.3), gives the Brascamp–Lieb variance inequality. The finite-volume use in [the static proof](static.md) exploits the quadratic component of the potential.
- [Harmonic lattice preparation example](https://arxiv.org/pdf/1702.08686), equation (6), uses zero displacements and random velocities. Such preparation is established. We choose the momentum variance to match the **total bulk energy** of the specified anharmonic Gibbs chain.

Search terms included pinned and boundary-driven anharmonic chains, Fourier current, energy fluctuation fields, kinetic initialization, transfer operators, canonical variance inequalities and propagation bounds. This pass did not establish priority for the full set of claims. Bulk velocity flips, other random scatterers, additional deterministic forcing, and the harmonic approximation change the hypotheses.

## Equilibrium enclosure

- [Trefethen and Weideman, *The Exponentially Convergent Trapezoidal Rule*](https://people.maths.ox.ac.uk/trefethen/sirev56-3_385.pdf), Theorem 5.1, supplies the one-dimensional real-line strip estimate. The [certificate](certificate.md) applies it conditionally and gives the contour argument as well.
- [Zhu, Argentati and Knyazev](https://arxiv.org/pdf/1207.3240), equation (2.3), gives the residual inequality. A Hilbert–Schmidt norm bound supplies the missing spectral separation for this operator.

## Propagation and local energy

[Buttà and Marchioro, *Dynamics of infinite classical anharmonic crystals*](https://arxiv.org/pdf/1602.01294), Theorem 2.1 and equation (2.7), study deterministic infinite lattices and bounds on local energy growth. Their Theorem 2.2 uses an invariant measure for a propagation estimate. Here the finite chain receives stochastic boundary heat and the kinetic preparation is singular. The [weighted argument](local.md) controls actual energy and cumulative flux using the sign of the Langevin dissipation. We do not infer stochastic-chain equilibration from the infinite-system theorem.

## Memory and statistical tests

The physics and statistics have separate precedents. The question here is the time range in which the rule is justified by the actual boundary-driven dynamics.

- [Chan, *Optimal Difference-based Variance Estimators in Time Series*](https://arxiv.org/pdf/2112.15003), §2, Definition 1 and Examples 2.1 and 2.4, gives the normalized binomial weights and adjacent-block estimators. For two blocks the squared contrast is $M/2$ times the squared difference of block averages. This is an established statistic. The chain depends on size and observation time, with singular initial data under K. We prove the needed bounds directly.
- [Banerjee, Jack and Cates, *Role of initial conditions in 1D diffusive systems*](https://arxiv.org/pdf/2206.08739), equations (1), (2), (11) and (12), relates long-lived fluctuations of tracers and particle currents to the variance of the initial particle number in large windows. This is a close precedent for the importance of the initial fluctuation amplitude.
- [Lux, Müller, Mitra and Rosch](https://arxiv.org/pdf/1311.7644), main text and supplement, study the slow formation of equilibrium energy correlations in a quantum quench with a hydrodynamic description. [McRoberts and collaborators](https://arxiv.org/pdf/2108.11964), equation (14) and Figure 4, use spatial variance of site energy averaged over many spin-chain preparations as a relaxation measure. Our measurement is a single snapshot with growing blocks.
- [Franco, Gonçalves and Neumann](https://arxiv.org/pdf/1608.04317), Theorem 2.3, equation (2.14), gives a rigorous propagated initial field plus a noise component for an exclusion process with slow boundaries. This illustrates how the heat equation can coexist with preparation memory on the fluctuation scale. Transferring such a theorem to the pinned chain requires other arguments.

These checks cover initial susceptibility, hydrodynamic fluctuations, variance estimation under varying means and quench dynamics. They support a scoped comparison. There is no priority claim for the contrast, the physical principle or the time exponents.

## Information and fluctuations

- [Van der Vaart, *Superefficiency*](https://doi.org/10.1007/978-1-4612-1880-7_27) surveys Le Cam's null-set restriction on statistical estimators that would beat the available information. The [two-threshold proof](information.md) uses only a direct Gaussian likelihood calculation and translation continuity for measurable parameter sets. It quantifies a failure of a specified limiting distribution without a convergence-of-moments assumption.
- [Dechant and Sasa, *Fluctuation–response inequality out of equilibrium*](https://arxiv.org/pdf/1804.08250), especially equation (12), gives related information bounds on responses. The profile experiment keeps the two stochastic baths and all equations of motion fixed. The entire parameter dependence of K then enters through independent Gaussian initial momenta.
- The single-mode stochastic heat comparison in [the obstruction](information.md#4-what-to-test-instead) is motivated by fluctuation fields such as the exclusion process in the preceding section. We make no universality inference from this analogy. Our claim concerns the incompatibility of one proposed fluctuation law with a prescribed family of initial kinetic experiments.

## Finite stationary response

The [stationary note](stationary.md#sources-and-limits-of-this-comparison) records the closest sources for entropy production, heat current inequalities and homogeneous high-energy scaling. [Kundu and collaborators, *Green–Kubo formula for heat conduction in open systems*](https://arxiv.org/abs/0809.4543) give a linear-response approach for open systems. The [test recursion](conductance.md) uses inequalities for finite temperature differences and fixed-size continuity at equilibrium. It does not evaluate a Green–Kubo integral. This targeted search does not establish novelty of the bounds or of the commutator method.

## Harmonic control and integration

- [Roy and Dhar, *Heat transport in ordered harmonic lattices*](https://arxiv.org/pdf/0711.4318), equations (2.1) and (2.6). The fixed-end pinned specialization supplies a known large-size check for the [finite covariance derivation](harmonic-current.md).
- [Leimkuhler and Matthews](https://arxiv.org/pdf/1203.5428) discuss the BAOAB splitting. The [finite trial](trial.md) uses the Ornstein–Uhlenbeck step at the endpoints only. Its coupled step refinement is a numerical diagnostic.
