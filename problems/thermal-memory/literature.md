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
