# Reading the preparation from one snapshot

**Candidate theorem · 29 December 2026.** Consider the [quartic model](README.md) with the prescribed temperatures and frictions. Observe all **site energies** at one time, with no initial measurement. There is a decision rule whose probability of a wrong answer tends to zero for either preparation, in the windows below. Only spatial resolution, a bound on the observation time and an assumption on the smoothness of the initial profile are used. Temperature values and the conductivity are unnecessary.

| Initial profile | Observation | Sufficient microscopic time horizon $t=t_N$ |
|---|---|---|
| Unknown constant, matching baths | Any one deterministic time in $[0,t]$ | $o(N^{3/4})$ |
| Same | Simultaneously throughout $[0,t]$ | $o((N/\log N)^{3/4})$ |
| Unknown fixed $C^r$ profile, integer $r\ge1$ | Simultaneously throughout $[0,t]$ | $o(N^{a_r})$, $a_r=\min\{3b_r/4,(10+3b_r)/18\}$, $b_r=2r/(2r+1)$ |

For example $a_1=1/2$, $a_4=2/3$ and $a_{10}=5/7$. The exponents approach $13/18$. A simultaneous statement allows any observation time depending on the trajectory. For the constant case the deterministic-time assertion also holds for a time chosen independently of the entire trajectory. It does not require simultaneous accuracy. No claim of necessity is made for any of these exponents.

A later [tapered version](smooth.md#4-a-tapered-snapshot-contrast-for-unknown-profiles) improves the varying-profile window to $o(N^{3r/(4r+2)})$ for every fixed $r\ge1$. It leaves the flat cases and the original calculations here intact.

The two parts of the argument use different information. With kinetic data the unknown heat transferred through cuts can add large errors to block energies. Conditioning on the initial data near the cuts leaves a large random contribution from each independent interior. Arbitrary shifts cannot systematically reduce the resulting mean square. For Gibbs data we instead bound the actual fluctuation size.

## 1. Statistic and resolution

Use consecutive groups in the middle half, starting at site $\lceil N/4\rceil+1$ and ending no later than $\lfloor3N/4\rfloor$. A group consists of $r+1$ blocks of equal integer length $M$. Keep every full group and discard the remainder. Denote their count by $B$. Use $r=1$ for a constant. Let $H_{bh}$ be the sum of site energies in block $h$ of group $b$. Define
$$
 c_h=\frac{(-1)^h\binom rh}{\sqrt{\binom{2r}r}},\quad
 D_b=\frac{1}{\sqrt M}\sum_{h=0}^r c_h H_{bh},\quad
 P_b=\frac{\sum_{h=0}^r H_{bh}}{(r+1)M}.
$$
The squared coefficients sum to one by the binomial identity. These are standard [difference weights and adjacent-block estimators](literature.md#memory-and-statistical-tests). Use
$$
 S=\frac1B\sum_{b=1}^B(\tfrac53 P_b^2-D_b^2).
$$
Choose G if $S>0$, otherwise K. The coefficient $5/3$ lies halfway between the bounds $v_G/\mu^2\le4/3$ and $v_K/\mu^2=2$ proved in [the static calculation](static.md#2-variance-separation-by-scaling-and-convexity).

Write $w=\lceil\max\{128,41\log N,(64t)^{4/3}\}\rceil$. For a constant profile choose $w=o(M)$ and $M=o(N)$, requiring $M=o(N/\log N)$ for the simultaneous version. In the latter case we can and do take $M\gg\sqrt N$. Here and below $\gg$ means that the ratio tends to infinity. In the varying case choose
$$
 \max\{w,mD\}=o(M),\qquad M=o(N^{b_r}), \tag{1}
$$
where $m,D$ are the two scales in [the local Gibbs estimate (1)](gibbs-patches.md). The symbol $D$ without an index here denotes the permitted change in log density.
These restrictions allow the rounded geometric mean of the lower and upper scales. Indeed $t^{4/3}=o(N^{b_r})$ and $t^6/N^{10/3}=o(N^{b_r})$. The other terms from $mD=O(m\log N+m^2t^2/N^2)$ are lower order under the same hypothesis. Constants in the definition of $w$ or $m$ can be dropped for this choice.

Let $T_b^0$ be the temperature at the first site of group $b$, and $\mu_b=e(T_b^0)$. The initial [block moment bounds](static.md#4-gaussian-tests-and-blocks) give
$$
 \frac1B\sum_b (P_b(0)-\mu_b)^2=o_P(1)
$$
since $M\to\infty$ and $M/N\to0$. The [all-cut bound](local.md#5-all-cuts-including-both-baths) gives $\max_b\sup_{s\le t}|P_b(s)-P_b(0)|=O_P(w/M)$. Thus in both preparations $B^{-1}\sum_b P_b^2=B^{-1}\sum_b\mu_b^2+o_P(1)$ uniformly in time by Cauchy–Schwarz.

## 2. What can reach a cut under K

A needed consequence of the local bound is that the flux through a central cut can be computed, up to negligible error, from nearby initial **momenta alone**. Here is the comparison with explicit dependence on length scales. Take $L=\lceil K_0 w\rceil$ for a large fixed constant $K_0$. Around each block cut $i$ take sites $i-L+1,\ldots,i+L$ and evolve this isolated Hamiltonian interval with fixed zero exterior positions. Copy the actual initial conditions in it. For large $N$ all intervals avoid the baths. Denote the auxiliary integrated central current by $\widetilde F_i$.

On the good event in [the local estimate](local.md) with $u=40\log N$, every site in the true chain has energy at most $132w$. Initially any $w$ consecutive sites have energy at most $396w$. The auxiliary total energy is at most $C L$ by covering the interval and using the zero initial positions, and stays so by conservation. Constants here are independent of $K_0$. Put $\ell=L^{1/4}$. Both trajectories in each comparison have $|q|\le C\ell$, $|p|\le C\ell^2$, including the true neighbors immediately outside. Force derivatives are bounded by $C\ell^2$.

For each included site $j$ let $d_j$ be its distance to the nearer endpoint of the interval. The weighted maximum of $e^{d_j}(|\Delta q_j|+\ell^{-1}|\Delta p_j|)$, denoted by $Z$, initially vanishes. The interior equations are ordinary differential equations even on the noisy path, adjacent weights differ by at most a factor $\exp(1)$, and the unmatched forces at distance zero are bounded by $C\ell^3$. Hence
$$
 Z(s)\le C\ell^2s+C\ell\int_0^s Z(v)\,dv\le C\ell^2s\exp(C\ell s).
$$
Choose $K_0$ large enough that $C\ell t\le L/4$, using $64t\le w^{3/4}$. At the central cut both distances are $L-1$. Polynomial factors from the current and time integration are absorbed by the exponential, so
$$
 \max_i\sup_{s\le t}|F_i(s)-\widetilde F_i(s)|\le C e^{-L/2}
$$
on this event. The comparison is pathwise. We will **not** condition the probability law on this event.

## 3. A lower bound that survives arbitrary shifts

Call all sites in the cut intervals collars. Conditional on the initial momenta in their union, replace the fluxes by their auxiliary versions in the conservation formula. This gives
$$
 D_b(s)=Z_b+d_b(s)+\varepsilon_b(s).
$$
Here $Z_b$ is the initial contrast using only non-collar sites, subtracting each site's mean $e(T_i)$, and keeping the original normalization. The vector $d(s)$ includes the removed initial means, the actual initial collar energies and the signed auxiliary fluxes. It is a function of the collar momenta. The error has maximum $o_P(1)$ over groups and times by §2. The $Z_b$ are independent of all collars and of one another under the original K law.

Each $Z_b$ is a linear combination of independent $\chi_1^2-1$ variables with coefficients of size $O(1/\sqrt M)$ and bounded squared sum. There are only $O_r(L)$ discarded sites per group. Since $L=o(M)$ and $T$ varies by $o(1)$ across a group, the variances are $2\mu_b^2+o(1)$ uniformly and the fourth moments are bounded. Therefore
$$
 B^{-1}\|Z\|^2=B^{-1}\sum_b2\mu_b^2+o_P(1).
$$
For any fixed $s$, condition on the collars and let $u=d(s)/\|d(s)\|$ or zero if the denominator vanishes. Then
$$
 \|Z+d(s)\|^2\ge\|Z\|^2-\langle Z,u\rangle^2 .
$$
The conditional expectation of the loss is bounded by the largest variance. Since $B\to\infty$, this loss divided by $B$ vanishes in probability. The triangle inequality for the norm absorbs $\varepsilon$ even if $d$ is large. Since $\mu_b\ge3/4$, this proves $S\le -3/16+o_P(1)$ under K at any prescribed time.

For simultaneous accuracy use a time mesh of spacing at most $N^{-4}$ and at most $O(N^5)$ points. For every conditional unit direction the log moment generating function of $\langle Z,u\rangle$ is at most $Cz^2$ at argument $z$ for $|z|\le c\sqrt M$. This follows by expanding $-x-\frac12\log(1-2x)$ for each coefficient times $z$, with $|x|\le1/4$. Thus the maximum projection magnitude on the mesh is $O_P(\sqrt{\log N})$ by exponential Markov and a union bound. In the simultaneous regimes $B\gg\log N$ and $M\gg\log N$. Between mesh points each true contrast changes by at most $C_r N^{-4}N^{5/4}/\sqrt M$ on the local good event by conservation and the total-energy bound. Apply the triangle inequality to the norm divided by $\sqrt B$ again. There is no need to differentiate a normalized direction through a zero of $d$.

## 4. Gibbs upper bound

At time zero subtract $e(T_i)$ inside every contrast. The resulting centered array satisfies [the transfer estimate (3)](static.md#4-gaussian-tests-and-blocks) for any fixed number of groups. The amount subtracted from $D_b$ is $O_r(\sqrt M(M/N)^r)=o(1)$ uniformly by (1) in the varying case, and exactly zero in the flat case. Indeed the coefficients take an order-$r$ finite difference of $e\circ T$ at spacing $M/(N+1)$ across blocks, for each offset within a block. The derivative of this order is bounded. By the uniform fourth-moment and two-group convergence argument in the static proof,
$$
 B^{-1}\sum_b D_b(0)^2=B^{-1}\sum_b v_G(T_b^0)+o_P(1).
$$
Under varying temperatures [the Gibbs cut bound (2)](gibbs-patches.md) and (1) imply $\max_b\sup_{s\le t}|D_b(s)-D_b(0)|=o_P(1)$. Hence the displayed relation holds simultaneously. For a flat profile with matching baths the Gibbs law is invariant. At any deterministic time the result follows directly by stationarity.

For the flat simultaneous assertion it remains to give an upper tail strong enough for a polynomial time mesh. Write $v=v_G(T)$, and $D$ for the vector of contrasts. Under flat G for every fixed $R$, uniformly over real $\|z\|\le R\sqrt B$, the transfer bound gives
$$
 \log\mathbb E e^{\langle z,D\rangle}\le \tfrac v2\|z\|^2+o(B).
$$
Indeed the individual coefficients of the site energies are $O(\sqrt{B/M})=o(1)$ by the simultaneous flat resolution in §1. The coefficients sum to zero and have squared sum $\|z\|^2$. Their total variation is $O(\sum_b |z_b|/\sqrt M)=O(B/\sqrt M)$. The operator norm product in [the proof of (2)](static.md#3-a-transfer-estimate-for-varying-temperatures) costs at most a constant plus a constant times this variation in the log. Taylor remainders are bounded by the largest absolute coefficient times a constant times $\|z\|^2$. Both costs are $o(B)$.

Here is a useful conversion to a bound on $\|D\|^2$ without assuming independence of the groups. For a standard Gaussian vector $g$ of dimension $B$ independent of the system and $0<\lambda<1/v$, average $\exp(\sqrt\lambda\langle g,D\rangle)$ over $\|g\|\le R\sqrt B$. Its expectation including the Gibbs randomness is at most
$$
 e^{o(B)}(1-\lambda v)^{-B/2}.
$$
For fixed $D$ the truncated integral is nondecreasing in $\|D\|$ by symmetry and monotonicity of the hyperbolic cosine. At $\|D\|^2=B(v+\delta)$ it is at least $\frac12\exp(\lambda B(v+\delta)/2)$ if $R>2+\sqrt{\lambda(v+\delta)}$. This follows by completing the square and using $\Pr(\|g\|\le2\sqrt B)\ge3/4$. For any fixed $\delta>0$ choose $\lambda$ small enough that $\lambda(v+\delta)+\log(1-\lambda v)>0$. The upper tail at $v+\delta$ is at most $e^{-c_\delta B}$ for large $N$. By stationarity the estimate holds at each mesh time. Since $B\gg\log N$, a union bound and the same true-contrast interpolation used for K yield simultaneous control of the upper tail.

Combining with §1 and the [gap](static.md#2-variance-separation-by-scaling-and-convexity) yields $S\ge 3/16-o_P(1)$ under G, in the corresponding sense in each case. This completes the decision argument.

## 5. Interpretation

The two laws of the observed energy vector have total variation distance tending to one for the stated profiles and times. In the flat case the kinetic contrasts could have additional shifts far larger than their initial fluctuations. The lower bound uses only the component of the initial randomness left after projecting away that shift. Neither the full kinetic fluctuation law at those times nor the macroscopic dynamics at time $N^2t$ follow from this decision result.

The [reference implementation](experiments/snapshot.py) expects true site energies, with full walls at the endpoints. It accepts a user-selected block length, since the asymptotics provide no calibrated block size or finite-size error guarantee.
