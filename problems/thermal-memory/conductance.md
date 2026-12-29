# A positive lower secant conductance at each finite size

**Candidate consequence of the [stationary estimates](stationary.md).** The sign of the stationary current alone would allow $J$ to vanish cubically as the temperature difference goes to zero. This argument rules that out for the specified pinned quartic model. It uses the stationary entropy identity and finite-size continuity, with no assumption of differentiability.

For each fixed $N\ge2$ there is $c_N>0$ such that
$$
J/(a-b)\ge c_N\qquad(a\ne b),
\tag{1}
$$
uniformly over the allowed temperatures and frictions. A recursively specified equilibrium integral gives a positive lower estimate near equal temperatures. A deliberately crude explicit version is
$$
(10^4N)^{-20N}\ \le\
\liminf_{\substack{a,b\to T\\a\ne b}}\frac{J}{a-b}
\ \le\
\limsup_{\substack{a,b\to T\\a\ne b}}\frac{J}{a-b}
\ \le\ \frac{\sqrt{T+5/13}}4.
\tag{2}
$$
The temperature limit is taken at fixed size. The first bound is far too small to infer a macroscopic transport law.

## 1. Turning the commutators into a current inequality

Use the notation of the stationary note. Let
$$
u_i=s_i+p_i/\tau_i,\qquad
\sigma=\sum_{i=L,R}\gamma_i\tau_i\mathbb E u_i^2=J(1/b-1/a)
$$
where $s_i$ is the momentum score of the stationary density. All tests below are smooth with polynomial growth of every derivative. These identities are valid by the moment bounds, energy localization and integration by parts with the finite Fisher information. In particular for the two-component vector
$$
\mathcal R(h)=(\gamma_L a\,\partial_{p_1}h,\ \gamma_R b\,\partial_{p_N}h)
$$
stationarity gives $\mathbb E A h=\mathbb E[u\cdot\mathcal R(h)]$. Define first-order operators on tests by
$$
P_j=\partial_{p_j}-p_j/a,\qquad Q_j=\partial_{q_j}+F_j/a,
$$
using the left temperature throughout. The initial and terminal integrations by parts are
$$
\mathbb E P_1 h=-\mathbb E[u_L h],\qquad
\mathbb E(\partial_{p_N}-p_N/b) h=-\mathbb E[u_R h].
$$

Write $d_{jk}=\partial_{q_j}F_k$, a symmetric tridiagonal matrix, and $k_j=d_{j,j+1}=W''(q_{j+1}-q_j)\ge1$ for $j<N$. The commutators are
$$
[P_j,A]=Q_j,\qquad [Q_j,A]=\sum_k d_{jk}P_k.
$$
Because $d_{jk}$ is independent of all momenta, it commutes with $P_k$. Define two-component tests $\mathcal P_j(h)$ and $\mathcal Q_j(h)$ recursively, starting from $\mathcal P_1(h)=(-h,0)$. For $j<N$ put
$$
\begin{aligned}
\mathcal Q_j(h)&=\mathcal P_j(Ah)-\mathcal R(P_j h),\\
v&=h/k_j,\\
\mathcal P_{j+1}(h)&=\mathcal Q_j(Av)-\mathcal R(Q_jv)
-\sum_{k=\max(1,j-1)}^j\mathcal P_k(d_{jk}v).
\end{aligned}
$$
All rational tests so generated have smooth polynomially bounded derivatives because $k_j\ge1$. Induction gives
$$
\mathbb E P_j h=\mathbb E[u\cdot\mathcal P_j(h)],\qquad
\mathbb E Q_j h=\mathbb E[u\cdot\mathcal Q_j(h)]\quad (j<N \text{ for the second identity}).
$$
In fact the second identity follows by taking the commutator expectation for $[P_j,A]$. In $[Q_j,A]v$ the forward term is exactly $P_{j+1}h$, giving the first identity at $j+1$.

Subtract the terminal integration by parts at temperature $b$ from the transported one at $a$. For every such $h$ one obtains the identity
$$
(1/b-1/a)\mathbb E[p_N h]
=\mathbb E[u\cdot\Psi(h)],\qquad
\Psi(h)=\mathcal P_N(h)+(0,h).
\tag{3}
$$
With $\mathcal C(h)=\sum_{i=L,R}\mathbb E[\Psi_i(h)^2]/(\gamma_i\tau_i)$, weighted Cauchy-Schwarz implies
$$
\frac{J}{a-b}\ge \frac{(\mathbb E[p_Nh])^2}{ab\,\mathcal C(h)}
\tag{4}
$$
for $a\ne b$ and nonzero numerator. Taking $h=p_N$, the numerator is $m_R^2\ge1$ by the contact bound, allowing either bath ordering. Section 4 of the stationary note bounds $\mathcal C(p_N)$ over the allowed bath parameters for fixed $N$. Coefficients in the finite recursion stay bounded on the parameter box. This proves (1).

## 2. A lower bound using only equilibrium data

Hold the frictions fixed and let $a,b\to T$. By the same finite-size continuity, the numerator approaches $T^2$ and $\mathcal C(p_N)$ approaches the canonical value $\mathcal C_T(p_N)$ obtained by setting both temperatures equal to $T$ in the recursion and using the Gibbs law. The latter value is positive since otherwise (4) would contradict the uniform upper bound from the stationary note. Therefore
$$
\liminf_{a,b\to T,\ a\ne b}\frac{J}{a-b}\ge \mathcal C_T(p_N)^{-1}.
$$
All tests in the recursion contain only finitely many differentiations and products for fixed $N$. More generally choosing $h$ in a finite-dimensional trial space in (4) gives a quadratic optimization using equilibrium integrals. No claim that optimization recovers the actual conductance is required.

## 3. Explicit, conservative dependence on size

Here are details to give at least one numerical lower expression without a high-dimensional integral. Work at equal temperature $T$ and set $z=(q,p)$. Expand each test using terms of the form
$$
z^\alpha \prod_{\ell=1}^{N-1} k_\ell^{-n_\ell},\quad n_\ell\ge0,\qquad
s=|\alpha|+\sum_\ell n_\ell.
$$
Use the sum of absolute coefficient values as a bound without requiring a unique representation. For a term of size $s$, the sum of these coefficient bounds over all its first derivatives is at most $24s$. Indeed the derivative of $k_\ell$ has coefficient sum 12 at each of the two affected coordinates. Each derivative increases the size by at most two. Each force polynomial has coefficient sum at most $22$ and degree at most three. Every $d_{jk}$ has coefficient sum at most $66$ and degree at most two.

Application of $A$ increases the size by at most three. The position derivatives are multiplied by a single momentum, and momentum derivatives lower the degree by one before multiplication by a force. Application of $P_j$ or $Q_j$ also increases size by at most three. For $s\le10N$ each of these operations costs a coefficient factor at most $6000N$. For $A$ use $22\cdot24s$ and for $P_j,Q_j$ use $24s+22$. The same $6000N$ majorant covers multiplication by $1/k_j$, multiplication by $d_{jk}$ and a terminal momentum derivative.

Expand $\mathcal Q_j$ inside the recursion for $\mathcal P_{j+1}$. Each continuation to $\mathcal P_j$ or $\mathcal P_{j-1}$ increases the size by at most seven, counting division by $k_j$ and up to two applications of $A$. A terminal $\mathcal R$ branch increases it by at most nine, counting its derivative. Thus starting at $p_N$ the size stays at most $10N$. There are at most $5^N$ terminal branches, each involving at most $3N+1$ of the preceding operations. Here the two components of a terminal $\mathcal R$ are counted as one branch, with a final weighted norm factor at most $\sqrt8$ since $\sum_i\gamma_i\tau_i\le8$. A terminal $\mathcal P_1$ has weighted factor at most $\sqrt2$.

Under the canonical law, $2\mathcal H\le z\cdot\nabla\mathcal H\le4\mathcal H$. Integrating the divergence of $z\mathcal H^j e^{-\mathcal H/T}$ gives
$$
\mathbb E_T\mathcal H^{j+1}\le T(N+2j)\mathbb E_T\mathcal H^j,\qquad j\ge0.
$$
In particular $\mathbb E_T\mathcal H^{10N}\le(42N)^{10N}$. Since $|z|^2\le2\mathcal H$ and each $k_\ell\ge1$, Hölder's inequality bounds the $L^2$ norm of every term with $s\le10N$ by $(84N)^{5N}$. Combining the branch bounds by the triangle inequality,
$$
\sqrt{\mathcal C_T(p_N)}
\le\sqrt2+3\cdot5^N(6000N)^{3N+1}(84N)^{5N}
\le(10^4N)^{10N},\quad N\ge2.
$$
The initial $\sqrt2$ accounts for $(0,p_N)$ at equilibrium. This proves the lower inequality in (2), with the upper inequality supplied separately by the stationary note.

The substantial issue is optimizing the length dependence. The recursion is an exact test identity. Estimating every derivative and term independently can lose most of its content. The lower bound proves positivity at finite size. The limit of $NJ_N$ remains unresolved.

## 4. An exact harmonic check

For this check only replace $W$ by $x^2/2$, retaining the full walls. Now $k_j=1$, $d_{jj}=-3$ and the force matrix has constant diagonals. Put $p_{N+1}=0$ and $\mathcal P_0=0$. Applying the recursion to $h=p_{j+1}$ yields
$$
 \mathcal P_{j+1}(p_{j+1})
 =\mathcal P_j(p_j+p_{j+2})-\mathcal P_{j-1}(p_{j+1})
 -\mathcal R\left((F_jp_{j+1}-p_j F_{j+1})/a\right).
$$
Indeed $A^2p_{j+1}=p_j-3p_{j+1}+p_{j+2}$ and $P_j F_{j+1}=-p_jF_{j+1}/a$. Subtract $\mathcal P_j(p_j)$ and sum from $1$ to $N-1$. The two off-diagonal sums cancel. The only momentum derivatives in the remaining sum hit $p_1$ or $p_N$, giving
$$
 \Psi(p_N)=(-p_1+\gamma_L F_2,\ p_N-\gamma_R(b/a)F_{N-1}).
$$
At equilibrium momenta are independent of positions, each with variance $T$, and $\mathbb E F_j^2=3T$ by integration by parts. The lower bound for the harmonic chain from §2 is therefore
$$
 [R_0+3(\gamma_L+\gamma_R)]^{-1},
$$
uniformly positive in size. For $N=2$ this is the exact conductance. For equal frictions see also the [finite-size harmonic formula](harmonic-current.md). Indeed stationarity of $q_i^2$ and $q_1q_2$ gives $\mathbb E[q_1p_2]=J=-\mathbb E[p_1q_2]$. Stationarity of $p_1p_2$ gives zero cross momentum. Writing $x_i=\mathbb E q_i^2$, $y=\mathbb E q_1q_2$, stationarity of $p_1q_2,p_2q_1$ yields $x_2=3y-\gamma_L J$ and $x_1=3y+\gamma_R J$. The two identities for $p_i q_i$ then give $m_L-m_R=3(x_1-x_2)$. Substitute the boundary heat balance. The [rational tests](verification/test_stationary.py) also solve the full harmonic covariance equations at small sizes.

In the quartic chain the recurrence differentiates $1/k_j$ and no such telescoping argument has been established. This is an identified obstruction to using the same trial unchanged, with no conclusion on the actual size dependence.

## 5. A polynomial alternative at two sites

In the quartic $N=2$ chain set $k=W''(q_2-q_1)$ and choose $h=kp_2$. The first division in the recursion disappears. Using $A^2p_2=kp_1+d_{22}p_2$ and that $\mathcal R$ kills position-only terms gives
$$
 \Psi(h)=\left(-kp_1+(d_{11}-d_{22})p_2+\gamma_L F_2,\quad
                 kp_2-\gamma_R(b/a)F_1\right).
$$
One can use both orientations at once. Apply (3) also to the reflected problem with endpoint temperatures swapped and $h=kp_1$, reorder the components and negate. Its two entries in the original order are
$$
 (-kp_1+\gamma_L(a/b)F_2,\quad kp_2+(d_{11}-d_{22})p_1-\gamma_R F_1).
$$
Take a weighted average of the identities with weight $\lambda$ on the first one and $1-\lambda$ on the second before applying Cauchy–Schwarz. At equal temperatures the factor paired with $1/b-1/a$ tends to $T\mathbb E_T k$ in either identity. Use independence of momenta and positions, reflection and $\mathbb E F_i^2/T=-\mathbb E d_{ii}$. The cost of $D=d_{11}-d_{22}$ is multiplied by $\lambda^2/\gamma_L+(1-\lambda)^2/\gamma_R$, minimized at $\lambda=\gamma_L/(\gamma_L+\gamma_R)$. With $G=\gamma_L+\gamma_R$ this proves
$$
 \liminf_{a,b\to T,\ a\ne b}\frac{J}{a-b}
 \ge\frac{(\mathbb E_T k)^2}
 {R_0\mathbb E_T k^2+G^{-1}\mathbb E_T D^2+G\mathbb E_T[-d_{11}]}.
 \tag{5}
$$

For an explicit estimate set $y=q_2-q_1$, $z=q_2+q_1$. The potential is
$$
 U=y^2+z^2/2+(5y^4+6y^2z^2+z^4)/16 .
$$
Write $Y=\mathbb E y^2$, $Z=\mathbb E z^2$, $C=\mathbb E y^2z^2$ at equilibrium. The virial identities in these coordinates give
$$
 2Y+5\mathbb E y^4/4+3C/4=T,\qquad
 Z+\mathbb E z^4/4+3C/4=T.
$$
Thus $Z\le T$, $Y\le T/2$, and $C\le4T/3$. We have
$$
 \mathbb E k^2=1+36T/5-42Y/5-27C/5,\quad
 \mathbb E D^2=36C,\quad
 \mathbb E[-d_{11}]=3+3Z/2+9Y/2.
$$
A lower bound for $Y$ follows by Cauchy–Schwarz and two integrations by parts,
$$
 T^2=(\mathbb E[yU_y])^2\le Y\mathbb E U_y^2
 =YT(2+15Y/4+3Z/4),\qquad
 Y\ge y_0:=\frac{T}{2+21T/8}.
$$
Use $Z\le T-3C/4$ in the denominator of (5) and define
$$
 d=9G/2-42R_0/5,\quad c=36/G-27R_0/5-9G/8,\quad
 B=R_0(1+36T/5)+G(3+3T/2).
$$
The denominator is at most $B+dY+cC$. If $d>0$ use $Y\le T/2$ and otherwise $Y\ge y_0$. If $c>0$ use $C\le4(T-2y_0)/3$ and otherwise zero as a lower bound. With the resulting upper bound $B_*$, the explicit conductance floor is $(1+3y_0)^2/B_*$. The [rational checks](verification/test_stationary.py) evaluate this expression at representative temperatures. This improvement over (2) only concerns two sites.
