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

## One-snapshot decision

The [candidate test](snapshot.md) takes equal-length block energies in the middle half of the chain. For a flat profile let $P$ be the average site energy in a pair of adjacent blocks of length $M$ and $D$ their energy difference divided by $\sqrt{2M}$. Average $5P^2/3-D^2$ across pairs. A positive value predicts G. The expected asymptotic separation in probability is at least $3/16$ on each side of zero. In K the proof gives a one-sided bound on the score, with no assumption that positive-time block energies remain Gaussian.

- At constant temperature with matching baths, the error tends to zero at each prescribed time $o(N^{3/4})$. For simultaneous correctness up to the horizon the current proof uses $o((N/\log N)^{3/4})$.
- With an unknown fixed $C^r$ profile, use an order-$r$ contrast. The simultaneous windows are $o(N^{1/2})$ for $r=1$, $o(N^{2/3})$ for $r=4$ and $o(N^{5/7})$ for $r=10$. These rely on a separate [local Gibbs argument](gibbs-patches.md).
- The conclusion concerns spatially resolved measurements and a growing number of groups. Both preparations may still obey exactly the same macroscopic heat equation.

## Smooth observation

The [smooth-test extension](smooth.md) separates the laws of one broad plateau energy at every prescribed time $o(N^{3/4})$ under any fixed Lipschitz profile. For K a Gaussian component survives independently of the random flux shifts. This gives a gap in characteristic functions, weaker than consistency of a classifier from one scalar. A field decomposition requires a joint subsequential limit with a locally integrable spatial primitive.

For unknown fixed $C^r$ profiles, tapering the block edges extends simultaneous snapshot discrimination to $o(N^{3r/(4r+2)})$. In particular every fixed power below $3/4$ is covered for sufficiently smooth profiles, with a fixed sufficiently high difference order. This does not include general $o(N^{3/4})$ for a single fixed order. If the initial profile is known, the one-time test reaches $o(N^{3/4})$ even for Lipschitz data.

## Finite-size check

In the [first numerical trial](trial.md) the kinetic decision failed frequently at short block length. The original rule has the wrong expected sign at time zero for kinetic data in blocks of length four. Larger blocks reduce the bias and leave fewer disjoint samples. On the [reserved second seed](trial.md#reserved-run), the product correction improved the time-zero kinetic count from 47 to 113 out of 128 at length four, retaining 128/128 Gibbs successes. By time four this same length yielded only one corrected kinetic success. At length 32 the flat-profile pooled rule gave 100/128 kinetic and 119/128 Gibbs successes at time four. The pooled rule also admits a two-dimensional projection proof for the flat case.

## At the diffusive time scale

The [two-threshold argument](information.md) uses a sine-shaped perturbation of at most 1% of the uniform **energy** at bath temperature $1.5$. For every candidate conductivity let $\kappa_{\max}$ be its maximum on $[1.48,1.52]$. Fix any $0<t\le1/(100\kappa_{\max})$. If a model centers the first sine mode at the heat equation's answer at time $N^2t$ and assigns a Gaussian variance obtained solely from the current local Gibbs variance, the resulting fluctuation limit can hold for at most a null set of perturbation amplitudes in that family. The bound does not decide whether G and K have the same law at this time. In particular the unperturbed profile could be exceptional.

In a separate [controlled experiment](patterns.md), a growing number of small imposed temperature bumps allow one-snapshot separation through any prescribed microscopic time $o(N)$. The signs are recorded and used only to evaluate the decoder. The profiles converge to a constant but vary with $N$.

## Stationary conductance

At each fixed $N$ the [stationary bound](stationary.md) and [test recursion](conductance.md) give
$$
 0<c_N\le J_N/(a-b)<(\gamma_L^{-1}+\gamma_R^{-1})^{-1}
$$
for unequal baths, with a stronger upper bound using the endpoint force distributions. In the ordered limit of $a,b\to T$ at fixed $N$ the candidate secant conductance lies between $(10^4N)^{-20N}$ and $\sqrt{T+5/13}/4$ in the sense of lower and upper limits. The size dependence of the lower bound is far too weak for Fourier scaling.

For **two sites only**, with unit frictions, [the polynomial trial](conductance.md#5-a-polynomial-alternative-at-two-sites) improves the lower bound as follows. The upper column uses the friction-specific bound of [the stationary proof](stationary.md).

| $T$ | Lower bound on liminf | Upper bound on limsup |
|---:|---:|---:|
| 1 | $3721/37592$ | $9/31$ |
| 1.5 | $27889/349220$ | $49/150$ |
| 2 | $2809/42224$ | $31/88$ |

The rational checks also recover the exact harmonic two-site conductance $1/8$ at unit frictions. Replacing the quartic potentials by quadratic ones changes the physical problem.

## Harmonic control

For quadratic pins and bonds the [mean comparison](harmonic.md) bounds the difference between G and K expectations of bounded-variation energy tests by $O(1/N)$ **at every time**. Their [centered fluctuation variances](harmonic-fluctuations.md) retain a factor of two through microscopic times $o(N)$. With both frictions one, the [stationary current](harmonic-current.md) tends to $(1-\sqrt3/2)(a-b)$, which violates the proposed inverse-length scaling. This control allows preparation-independent macroscopic means and long-lived fluctuations in the same system.

## Outstanding tests

The conductivity, the stationary profile, the diffusive evolution and the relation between the two positive-time macroscopic profiles on that scale are unresolved here. Changing a preparation's fluctuation variance and changing its deterministic macroscopic limit are separate effects.
