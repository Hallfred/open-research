# Energy crossing an interior cut under local Gibbs data

**Candidate proof · 29 December 2026.** This note treats preparation G for the [pinned quartic chain](README.md). The initial temperatures $T_i=T_0(i/(N+1))\in[1,2]$ need only be Lipschitz as a function of the macroscopic coordinate. Write $\beta_i=1/T_i$. For a bond $i$ define the signed flux
$$
 F_i(s)=\int_0^s -\tfrac12(p_i+p_{i+1})V'(q_{i+1}-q_i)\,dv,
$$
with the integrand evaluated at time $v$. The main estimate applies simultaneously throughout the middle half of the chain. It controls the change of the initial density along auxiliary trajectories without requiring this law to be invariant.

Let $t=o(N^{3/4})$, and set
$$
 m=\left\lceil K\left[(\log N)^2+t(\log N)^{1/4}+\frac{t^2}{N^{2/3}}\right]\right\rceil,
 \qquad D=A\left(\log N+\frac{m t^2}{N^2}\right),\qquad
 \ell=D^{1/4}.
 \tag{1}
$$
Choose large fixed $A$, then large fixed $K$. In this range $m=o(N)$, $D^{3/2}=o(m)$ and $D=o(m)$. The second relation holds because $(\log N)^{3/2}=o(m)$ and $m^{1/2}t^3/N^3=o(1)$. With probability $1-O(N^{-40})$,
$$
 \max_{i\ {\rm in\ middle\ half}}\ \sup_{0\le s\le t}|F_i(s)|
 \le C\sqrt{mD}.
 \tag{2}
$$
Thus any interior test with total variation at most $C/\sqrt M$ changes by at most $C'\sqrt{mD/M}$ on this event. The event works for all such tests simultaneously. For $M$ comparable to $N$ this vanishes if $t=o(N^{13/18})$. More generally, for $0<b<1$, one can impose
$$
 \max\{mD,t^{4/3}\}=o(M),\qquad M=o(N^b)
$$
whenever $t=o(N^{\min(3b/4,(10+3b)/18)})$. Indeed $mD=O(m\log N+m^2t^2/N^2)$, and the largest power at longer times is $t^6/N^{10/3}$. The condition involving $t^{4/3}$ is optional for the Gibbs estimate.

## 1. Two auxiliary dynamics

Write $\hat e_i=E_i$ with full walls. First evolve the full initial sample by the deterministic Hamiltonian $H^\circ=\sum_i\hat e_i$, removing both baths. Call this the nominal chain. Its initial law $P$ is G. It need not be stationary.

For each site $k$ also take an auxiliary interval $I_k=[k-m,k+m]\cap[1,N]$. Where a side is clipped by the physical wall, retain that wall with its full weight. At each other side hold the initial position of the immediate exterior neighbor fixed and include the full bond to it in the auxiliary Hamiltonian. Copy the initial data on $I_k$ and evolve without baths. The same construction is used for every cut in (2) by taking $k=i$. It suffices to compare in the central portion $|j-k|\le m/2$ of each interval.

The nominal chain will be controlled simultaneously at all its sites by the auxiliary intervals. The actual chain with baths will be compared to the nominal chain only at macroscopic distance from its endpoints. This order avoids needing the actual boundary trajectories to have equilibrium-sized coordinates.

## 2. Probability bounds at time zero

Here are uniform bounds used below. The full negative log density is an even polynomial, uniformly strictly convex by the pinning and kinetic energies. Under any choices of uniformly positive bounded coefficients, every coordinate has uniformly bounded polynomial moments. Indeed linear tilts retain strict convexity, hence the ordinary Brascamp–Lieb Poincaré bound gives a uniform second derivative bound on the log moment generating function of the coordinate. The first derivative at zero is zero by symmetry. To obtain the stronger spatial tail, tilt by $zq_j^4$ for a sufficiently small fixed positive range $0\le z\le c$. This leaves the quartic coefficient of the pin positive and preserves the preceding symmetry and strict convexity bounds. Integrating $\mathbb E_z q_j^4\le C$ gives $\mathbb E\exp(cq_j^4)\le C'$. The momenta have bounded Gaussian variances.

Write $S=\sum_i\beta_i\hat e_i$ for the negative log density up to an additive constant. Use the same nominal and frozen interval Hamiltonians as in §1. For a single interval $I=I_k$, keep every exterior coordinate fixed and denote the resulting full-space map by $\Psi_v^I$. It is volume preserving by phase-volume conservation on each fixed exterior fiber. Writing $H_I$ for the interval Hamiltonian, the instantaneous drift of $S$ is
$$
 R_I=\sum_{j\in I}p_j(\partial_{q_j}S-\beta_j\partial_{q_j}H_I)
 =\sum_{j\in I}p_j\sum_{\substack{k\sim j\\1\le k\le N}}
 \frac{\beta_k-\beta_j}{2} V'(q_j-q_k).
 \tag{3}
$$
Physical wall and pin terms cancel, as their nominal coefficients agree exactly. A bond reaching a fixed exterior position also obeys (3). Conditionally on all positions at time zero, $R_I$ is centered Gaussian with variance bounded by
$$
 \frac{C}{N^2}\sum_{j\in I^+}(1+|q_j|^6),
$$
where $I^+$ includes the immediate exterior positions. This uses only the Lipschitz profile.

For completeness, the sixth-power sum is $O(m)$ except with probability at most $C\exp(-10D)$ under $P$. For each subset $J$ of $I^+$ the pin-tilt argument above gives
$$
 \mathbb E_P\exp\left(c\sum_{j\in J}|q_j|^4\right)\le\exp(C|J|).
$$
All selected pins may be tilted at once, since the lower bound on the Hessian is preserved and the derivative of the log partition function is at most $C|J|$. Set $n=|I^+|$ and let $y_{(j)}$ denote the decreasing order statistics of $|q_k|^4$ on this set. A union bound over subsets of size $j$ and $\binom nj\le(\exp(1)n/j)^j$ show that, except with probability at most $C\exp(-10D)$,
$$
 y_{(j)}\le C_0\left[\log(\exp(1)n/j)+D/j\right]\quad(1\le j\le n).
$$
Indeed $j$ simultaneous exceedances require their sum to exceed $j$ times the displayed threshold, and $C_0$ is chosen so the resulting probabilities are bounded by $\exp(-10D-j)$. Summing the $3/2$ powers gives at most $C(n+D^{3/2})\le C'm$ by comparison of the logarithmic sum with its integral and convergence of $\sum j^{-3/2}$. No independence of the positions is used.

It follows that for sufficiently large constants $B_1,B_2$ independent of $A,K$, a state drawn from $P$ violates any one of
$$
 |q_j|\le B_1\ell,\quad |p_j|\le B_1\ell^2\quad(j\in I^+),
 \qquad |R_I|\le B_2\sqrt{mD}/N
 \tag{4}
$$
with probability at most $C N\exp(-10D)$. Here we used the coordinate tails above and the conditional Gaussian tail after the sixth-power estimate.

## 3. Transporting the bound

Let $\tau_I$ be the first time $|S(\Psi_v^I x)-S(x)|$ reaches $D$ or any bound in (4) with its right side doubled is reached. For any fixed instant $v$ and any measurable event $E$ of the current full state,
$$
 P(v\le\tau_I,\ \Psi_v^I x\in E)\le \exp(D)P(E).
 \tag{5}
$$
This follows by changing variables under $\Psi_v^I$ and bounding the ratio $\exp(S(\Psi_v^I x)-S(x))$ on the stopped set. This argument needs only volume preservation.

Use a deterministic mesh of spacing at most $N^{-4}$ with $O(N^5)$ times in $[0,t]$. By (5), the probability that (4) fails at any mesh time at or before the stop of any interval is $O(N^7\exp(-9D))=O(N^{-40})$ for large fixed $A$. On the complement, interpolate to the next mesh point or stop, whichever comes first. While the doubled bounds hold the coordinate derivatives are bounded by $C\ell^2,C\ell^3$ respectively, and differentiation of (3) gives $|\dot R_I|\le C m D^{3/2}/N$. Across a mesh step these changes are smaller than the margins in (4), so the doubled coordinate and drift bounds cannot be reached. Finally,
$$
 |S(\Psi_v^I x)-S(x)|\le 2B_2t\sqrt{mD}/N\le D/2
$$
up to the stop by choosing $A\ge16B_2^2$. Therefore no interval stops during $[0,t]$ on this event. This proves simultaneous low coordinate bounds for every auxiliary trajectory under the original initial law.

## 4. From a current to an energy difference

For each interior cut $i$ in the middle half use $I_i$. Write $Y$ for the energy in its left part up to $i$, counting half the crossing bond and the entire left bond to the frozen exterior position. Its change is the negative of the auxiliary flux through the cut. Under a tilt $e^{zY}dP$ with normalization and $|z|\le c$ sufficiently small, all coefficients remain bounded above and bounded away from zero. Poincaré and the uniform moments in §2 give $\operatorname{Var}_z(Y)\le C\mathbb E_z|\nabla Y|^2\le C'm$, as there are $O(m)$ affected coordinates with polynomial local derivatives. Integrating the second derivative of the log moment generating function twice and applying exponential Markov at a parameter of order $\min(x/m,1)$ gives
$$
 P(|Y-\mathbb E_P Y|>x)\le2\exp[-c\min(x^2/m,x)].
$$
At $x=C\sqrt{mD}$ this is at most $2\exp(-10D)$ for a sufficiently large fixed $C$, since $D=o(m)$. Apply (5) at all mesh times before the stop and sum over cuts and times as above. Between mesh points $|\dot Y|$ is bounded by the central absolute current, at most $C D^{5/4}$ on the doubled coordinate bounds. Thus the auxiliary flux, the difference of these two partial energies, is at most $C'\sqrt{mD}$ simultaneously for all cuts and times with failure probability $O(N^{-40})$.

## 5. Propagation through the nominal chain

On this event stop the nominal dynamics at the first time any of its coordinates reaches $4B_1\ell$ in position or $4B_1\ell^2$ in momentum. The initial data satisfy (4) since the intervals cover all sites. Until the stopping time the Hessians of the forces' potentials on the compared ranges are bounded by $C_*\ell^2$. For $j\in I$ let $d_j$ be its distance to the nearer *artificial* end site of $I$, ignoring clipped ends at physical walls. There is at least one artificial end for large $N$. The two dynamics agree at physical walls, and the only unmatched forces are at artificial ends with $d_j=0$. Define
$$
 Z(v)=\max_{j\in I}\exp(d_j)
 \left(|q_j^\circ(v)-q_j^I(v)|+\ell^{-1}|p_j^\circ(v)-p_j^I(v)|\right).
$$
Neighboring weights differ by a factor at most $\exp(1)$. Integrating the equations and using equality at time zero gives
$$
 Z(v)\le C_*\ell^2v+C_*\ell\int_0^v Z(u)\,du
 \le C_*\ell^2v\exp(C_*\ell v).
$$
The source bound is the unmatched force $O_{B_1}(\ell^3)$ divided by $\ell$. Increase $K$ so that $C_*\ell t\le m/8$. In the central portion $d_j\ge m/2$, so each difference, and also its effect on any central current, is at most $C\exp(-m/4)$ after absorbing polynomial prefactors. At the center of the interval this rules out the nominal stopping time at that site. Since every site has its own interval, a first crossing is impossible. All the comparisons thus hold through time $t$.

The condition on the propagation exponent follows from
$$
 \frac{tD^{1/4}}{m}
 \le A^{1/4}\left[\frac{t(\log N)^{1/4}}{m}
       +\frac{t^{3/2}}{m^{3/4}N^{1/2}}\right]
 \le A^{1/4}(K^{-1}+K^{-3/4}).
$$
Choose $K$ last, making this sufficiently small for the central errors to decay exponentially in $m$. The constants in (4) can be chosen before $A,K$ since $D^{3/2}/m\to0$ for every fixed choice of these constants.

## 6. Restoring the baths

Apply the [local energy estimate](local.md) to the actual chain with $u=40\log N$. With failure probability $O(N^{-40})$ its site energies up to time $t$ are at most $C w$ with $w=O(1+\log N+t^{4/3})$. Since $D=O(1+\log N+t^{4/3})$ by $m\le N$ and $t\le N^{3/4}$, on the simultaneous good events actual and nominal coordinates are bounded by $C w^{1/4}$ in position and $C w^{1/2}$ in momentum. Compare these two trajectories on the interval $[2,N-1]$, using the actual and nominal positions at sites $1,N$ as separate time-dependent exterior data. There is no stochastic term on the compared interval and the initial data coincide. The previous weighted-distance argument with $\ell$ replaced by $w^{1/4}$ gives in the middle half an error at most
$$
 \operatorname{poly}(N)\exp(-c N+C w^{1/4}t)
 \le \exp(-c' N)
$$
for positions, momenta and currents. Indeed $w^{1/4}t=O(t(\log N)^{1/4}+t^{4/3})=o(N)$ in the stated range.

The accumulated errors from these two comparisons, even after multiplication by $t$, are negligible compared with $\sqrt{mD}$, because $m\ge K(\log N)^2$. The union bound over the exceptional events proves (2). For tests supported on the middle half, sum the exact continuity equation by parts. The total variation includes both jumps to zero at the support boundaries.

This argument uses the quartic pin in the simultaneous sixth-power estimate and the Gaussian momenta in the initial drift calculation. It does not apply to the kinetic preparation with singular initial positions.
