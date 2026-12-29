# A mesoscopic window for the pinned quartic chain

**Candidate proof · 29 December 2026.** This estimate concerns the actual dynamics with anharmonic pins, anharmonic bonds and two Langevin baths. It protects energy tests up to a growing time. It gives no claim about diffusive relaxation.

## [Model](README.md) and conclusion

Take $N\ge2$, $q_0=q_{N+1}=0$, $r_i=q_{i+1}-q_i$, $U(x)=V(x)=x^2/2+x^4/4$. The full Hamiltonian is
$$
\mathcal H=\sum_{i=1}^N[p_i^2/2+U(q_i)]+\sum_{i=0}^N V(r_i).
$$
Use the Hamilton equations in the bulk. At $b=1,N$ add $-\gamma_b p_b\,ds+\sqrt{2\gamma_b T_b^{\rm bath}}\,dB_b$ to $dp_b$, with independent Brownian motions, $1/2\le\gamma_b\le2$ and $1\le T_b^{\rm bath}\le2$.

Let $e_i$ be kinetic energy plus pin energy and half each incident interior bond. Give each fixed-end bond fully to its sole mobile site, so $\sum e_i=\mathcal H$. In the main problem $\hat e_i=e_i=E_i$. For this bound only, allow an alternative convention $\hat e_i$ for preparation and testing, counting each fixed-end bond with any coefficient in $[1/2,1]$. The proof uses $e_i$ for the continuity equation in either case.

Take any temperature array $1\le T_i\le2$ and one of the following preparations.

- Local Gibbs with density proportional to $\exp(-\sum_i\hat e_i/T_i)$.
- $q=0$, with independent centered Gaussian $p_i$ of variance $2e(T_i)$, where $e(T)$ is bulk Gibbs energy per site. The only assumption used here is $e(T)\le T$. This follows from finite-volume canonical integration by parts, since $z\cdot\nabla\mathcal H(z)\ge2\mathcal H(z)$ and its canonical mean is $2NT$. Take the thermodynamic limit.

Write $A_\phi(s)=N^{-1}\sum_i\phi(i/(N+1))\hat e_i(s)$ for Lipschitz $\phi$ on $[0,1]$. No endpoint restriction is imposed. For all $t,u\ge0$ set
$$
w=\left\lceil\max\{128,\log N+u,(64t)^{4/3}\}\right\rceil .
$$

**Claim.** With probability at least $1-3e^{-u}$, simultaneously over all such test functions,
$$
\sup_{0\le s\le t}|A_\phi(s)-A_\phi(0)|
\le 1400(\|\phi\|_\infty+\operatorname{Lip}\phi)\frac{w}{N}.
\tag{1}
$$

Thus if $t_N=o(N^{3/8})$, the left side times $\sqrt{N}$ tends to zero in probability and every fixed finite $L^p$ norm. The [initial joint central limit theorem](static.md) for finitely many such tests therefore persists throughout that window, with its original centering. Even centering by the current expectation gives the same conclusion. In particular, distinct limiting variances of the two preparations remain distinct there. The unscaled profiles persist for $t_N=o(N^{3/4})$. These are sufficient windows. The argument does not show when thermal memory actually disappears.

## 1. Initial energy bound without a transfer matrix

For each center $k$, put $f_i=\exp(-|i-k|/w)$ and $W_k=\sum f_i e_i$. Then $\sum_i f_i\le1+2w\le3w$ and, on neighboring sites, $|f_i-f_j|\le 2\min(f_i,f_j)/w$. We claim
$$
\mathbb E\exp(W_k(0)/8)\le \exp(3w).
\tag{2}
$$

For local Gibbs, tilt the density by $\exp(\theta W_k)$ for $0\le\theta\le1/8$. Its negative log density up to constants, $F_\theta$, has coefficients $a_i=T_i^{-1}-\theta f_i\in[3/8,1]$ on kinetic energies and pins. On interior bonds the coefficient is $(a_i+a_j)/2$. On fixed-end bonds the coefficients are at least $1/8$.

Under this tilted law integrate by parts in every coordinate to obtain
$$
\mathbb E_\theta \sum_i f_i (p_i\partial_{p_i}+q_i\partial_{q_i})F_\theta=2\sum_i f_i .
$$
The integrand is at least $W_k/4$ pointwise. Indeed, an interior bond at $i,j$ with $z=q_i-q_j$ contributes its coefficient times
$$
\frac{f_i+f_j}{2}(z^2+z^4)
+\frac{f_i-f_j}{2}(q_i+q_j)(z+z^3).
$$
The second term, including the coefficient, has absolute value at most
$$
\frac{8}{w}\big[f_i(q_i^2+q_i^4)+f_j(q_j^2+q_j^4)\big]
$$
by $(|x|+|y|)^m\le2^{m-1}(|x|^m+|y|^m)$ for $m=2,4$. Summing costs at most $16/w\le1/8$ of the weighted pin polynomials. The remaining pin coefficient is at least $1/4$. The positive terms for kinetic, bond and pin energies all dominate one quarter of the corresponding energy since $z^2+z^4\ge2V(z)$. The coefficients are uniformly positive, justifying integration by parts and differentiation. Therefore $\mathbb E_\theta W_k\le8\sum f_i\le24w$. Integrating the log partition derivative from zero to $1/8$ gives (2).

For the kinetic preparation only the kinetic terms survive initially. For each site its contribution to the log moment generating function at $1/8$ is $-\tfrac12\log(1-\sigma_i^2f_i/8)\le\sigma_i^2 f_i/8\le f_i/2$ since $\sigma_i^2\le4$. Independence proves (2).

The union bound and $w\ge\log N+u$ give
$$
\Pr\big(\max_k W_k(0)>32w\big)\le N e^{-w}\le e^{-u}.
\tag{3}
$$

## 2. Heat delivered by each bath

Measure heat as positive into the chain. For each endpoint let
$$
Q_b(s)=\gamma_b T_b^{\rm bath}s-D_b(s)+M_b(s),\qquad
D_b(s)=\gamma_b\int_0^s p_b(v)^2\,dv,\qquad
M_b(s)=\sqrt{2\gamma_b T_b^{\rm bath}}\int_0^s p_b(v)\,dB_b(v).
$$
Then $\langle M_b\rangle_s\le4D_b(s)$. The nonnegative exponential local martingale $\exp(M_b/2-\langle M_b\rangle/8)$ and its maximal inequality show that with probability at least $1-e^{-u}$,
$$
Q_b(s)\le4s+2u\qquad \text{for all }s\ge0.
\tag{4}
$$
For justification one may localize at rising total energies first. The coefficients are locally Lipschitz and Itô's identity for the total energy gives stopped expectation at most $\mathbb E\mathcal H(0)+8s$. Coercivity and passage to the limit exclude finite-time explosion.

In what follows use the event (3) and (4) for both endpoints. No independence between these three events is required.

## 3. First crossing for local energies

For $1\le i<N$ the rightward energy current is
$$
j_i=-\tfrac12(p_i+p_{i+1})V'(r_i).
$$
By the product rule, including the two endpoint bonds in full,
$$
W_k(s)=W_k(0)+\int_0^s\sum_{i=1}^{N-1}(f_{i+1}-f_i)j_i(v)\,dv+\sum_{b=1,N} f_b Q_b(s).
\tag{5}
$$

Stop at the first time some $e_i$ reaches $L=256w$. Until that time $|r_i|^4\le 8L$, $V'(r_i)^2\le4(1+r_i^2)V(r_i)$, and $|(p_i+p_{i+1})/2|^2\le e_i+e_{i+1}$. Consequently
$$
|j_i|\le4 L^{1/4}(e_i+e_{i+1}),\quad
\left|\sum_i(f_{i+1}-f_i) j_i\right|
\le\frac{16L^{1/4}}{w}W_k.
$$
Here $L\ge1$ and $2\sqrt{1+\sqrt{8L}}\le4L^{1/4}$. Using (4) in (5) and Grönwall's inequality yields
$$
W_k(s)\le(32w+8t+4u)\exp(16L^{1/4}t/w)\le44e\,w<132w
$$
through the stopped interval, since $64t\le w^{3/4}$. But $e_i\le W_i$. Continuity precludes the stopping time on $[0,t]$. The bound holds throughout and the integrated weighted flux in (5) is at most $132w$ in absolute value.

At $k=b$ the own-bath coefficient is one. Nonnegativity of $W_b(s)$ and (4) for the opposite endpoint in (5) give
$$
Q_b(s)\ge-32w-132w-(4t+2u)\ge-170w.
$$
Together with (4) this controls each bath separately. To bound total energy, each site has at least $\min(w,N)$ centers within distance $w$, so
$$
\mathcal H(s)\le e\frac{\sum_k W_k(s)}{\min(w,N)}
\le396\max(N,w).
$$

## 4. Test functions and limits

If $w\le N$, use the analogue of (5) for the test values. The integrated current cost after dividing by $N$ is at most
$$
\frac{8t L^{1/4}\operatorname{Lip}(\phi)}{N(N+1)}
\sup_{s\le t}\mathcal H(s)
\le 198\,\operatorname{Lip}(\phi)\frac{w}{N}.
$$
Each bath costs at most $170\|\phi\|_\infty w/N$. Replacing $e_i$ by $\hat e_i$ at both times costs at most $528\|\phi\|_\infty w/N$ by the two endpoint bounds. If $w>N$, the two total-energy bounds alone give $792\|\phi\|_\infty w/N$. This proves (1). Integrating its exponential tail in $u$ gives the same order $\big(1+\log N+t^{4/3}\big)/N$ in any fixed finite $L^p$ norm.

The exponent $3/8$ arises by combining the quartic speed bound $L^{1/4}$ with the energy available in a region of length $w$. Closing the bootstrap requires $t w^{1/4}\lesssim w$. This exponent measures a limitation of the energy estimate. The relaxation exponent is unknown.

## 5. All cuts, including both baths

One can remove the Lipschitz condition for block tests. Write
$F_j(s)=\int_0^s j_j(v)\,dv$ for $1\le j<N$, $F_0=Q_1$ and $F_N=-Q_N$.
Then for $0\le j<k\le N$,
$$
F_j(s)-F_k(s)=\sum_{j<i\le k}(e_i(s)-e_i(0)).
$$
If $k-j\le w$, the interval has energy at most $132\exp(1)w\le396w$ at **each** time by centering $W$ within the interval. Its energy change is bounded by $396w$ by positivity.

Suppose $w\le N$. For any cut choose $w$ consecutive sites whose $w-1$ internal cuts are within distance $w$ of it. On the event in §3,
$$
\sum_{\text{internal }i}\int_0^t|j_i(v)|\,dv
\le8t L^{1/4}\cdot396w\le198w^2 .
$$
Some internal cut therefore has $|F_i(s)|\le396w$ throughout $[0,t]$. By the preceding comparison the chosen cut satisfies $|F_j(s)|\le792w$. If $w>N$ compare each cut to $F_0$ directly, using $|Q_1|\le170w$. This gives the same bound. In particular with probability at least $1-3e^{-u}$,
$$
\sup_{s\le t}\max_{0\le j<k\le N}
\left|\sum_{j<i\le k}(e_i(s)-e_i(0))\right|\le1584w .\tag{6}
$$
Only the two wall sites can contribute additional differences for the optional convention. The bound then holds with constant $2112$.

In the main model, (6) implies that the entire spatial partial-sum field of [the static proof](static.md#4-gaussian-tests-and-blocks) retains its initial Brownian limit for $t_N=o(N^{3/8})$. Indeed the uniform distance between the initial and observed interpolants, divided by $\sqrt N$ when starting from unnormalized sums, is $o_P(1)$ simultaneously over the window. The same is true jointly as a path in rescaled time $s/t_N\in[0,1]$ with the limiting Brownian spatial path constant in time. At the scale of the empirical profile the analogous window is $t_N=o(N^{3/4})$. These bounds apply to both preparations without an invariant-law hypothesis.

The [algebra tests](verification/test_local.py) use direct differentiation at rational phase points to check the wall terms, signs, current and weighted continuity equation. They also check the deterministic constants separately from the stochastic estimates.
