# Thermal memory results

**29 December 2026 · Candidate mathematics and local checks.** All quantities refer to the [dimensionless pinned quartic model](README.md) unless a different model is named. No external validation or originality claim.

## Initial fluctuations

The [transfer and scaling calculation](static.md) predicts the same limiting energy profile for local Gibbs (G) and kinetic preparation (K). The variance per site of equilibrium-sized block fluctuations is $v_G(T)=T^2 e'(T)$ for G and $v_K(T)=2e(T)^2$ for K. The difference is at least $3T^2/8$. It is the variance of a large block's energy divided by the number of sites. It includes correlations among sites.

[Exploratory quadrature](experiments/equilibrium.py) on $[-5,5]$ gave these rounded values.

| Temperature | Energy per site | Variance G | Variance K | Difference |
|---:|---:|---:|---:|---:|
| 1 | 0.89187807 | 0.85048326 | 1.59089299 | 0.74040972 |
| 1.5 | 1.31287154 | 1.87836972 | 3.44726338 | 1.56889366 |
| 2 | 1.72762335 | 3.29924489 | 5.96936489 | 2.67012001 |

These digits were stable at 64, 96, 128 and 160 Gauss–Legendre nodes. The implementation differentiates the leading eigenvalue of the discrete kernel by symmetric perturbation. For $K'=dK/d\beta$, using an orthonormal eigenbasis and top index 1, it uses

$$
\lambda'_1=u_1^\top K'u_1,\qquad
\lambda''_1=u_1^\top K''u_1+2\sum_{j\ne1}\frac{|u_j^\top K'u_1|^2}{\lambda_1-\lambda_j}.
$$

The virial residual from pin and bond quadrature was below $10^{-10}$. A separate test compares finite inverse-temperature differences and checks the partition function against explicit sums over every configuration of a small discretization. These checks do not bound truncation of the integral over the real line.

The independent [continuum calculation](certificate.md) encloses each of the twelve quantities in a closed interval of width $10^{-15}$. For example the excess variance at $T=1$ lies in $[0.740409723242373,0.740409723242374]$. It uses the residual of a trial function on the real line, including rigorous truncation and derivative error terms. The certificate is a candidate mathematical argument with executable arithmetic, pending external review.

## Growing microscopic times

The [weighted-energy argument](local.md) gives a bound of order $\log N+t^{4/3}$ in probability on the largest energy change in **any** interval through time $t$. It includes both bath exchanges. This preserves the whole spatial partial-sum fluctuation field for $t=o(N^{3/8})$ and the empirical energy profile for $t=o(N^{3/4})$. These sufficient bounds do not identify the relaxation scale.

## Outstanding tests

The conductivity, the stationary profile, the diffusive evolution and the relation between the two positive-time macroscopic profiles on that scale are unresolved here. Changing a preparation's fluctuation variance and changing its deterministic macroscopic limit are separate effects.
