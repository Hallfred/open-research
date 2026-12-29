# Stationary heat flow and a bound from the endpoint forces

**Candidate derivation, 29 December 2026.** Use the [pinned quartic chain](README.md) with $N\ge2$ and the indicated bath parameter ranges. This note treats the finite stationary chain. Strict flow from hot to cold is established prior work. The quantitative question here is how much the endpoint forces improve a contact-only bound. The derivation needs independent review.

Write $\tau_L=a$, $\tau_R=b$. For $i=L,R$, use $p_i,q_i$ for the variables at sites $1,N$ respectively and $\bar i$ for the opposite endpoint. Denote the Hamiltonian force by $F_i=-\partial_{q_i}\mathcal H$, the mean stationary rightward current by $J$, and put
$$
m_i=\mathbb E p_i^2,\quad
D_i=\mathbb E\operatorname{Var}(F_i\mid q_i),\quad
R_0=\gamma_L^{-1}+\gamma_R^{-1}.
$$
Here $D_i$ measures force variation left after knowing the endpoint's own displacement. Only the neighboring bond contributes to it.

## Results

If $a>b$, the proposed bounds are
$$
0<J<
\frac{a-b}{R_0+\displaystyle\sum_{i=L,R}
\frac{\gamma_i \tau_i m_{\bar i}}{m_iD_i-J^2}}
<\frac{a-b}{R_0}.
\tag{1}
$$
All denominators are strictly positive. For $a<b$ reverse the direction and exchange the baths. At equality of bath temperatures the canonical law is stationary and $J=0$. The inner bound is an inequality involving measurable stationary quantities. A weaker version, with each $m_iD_i-J^2$ replaced by $m_iD_i$, avoids the current on the right.

There is also an explicit near-equilibrium consequence. For any fixed $N$ and fixed frictions, as $a,b\to T\in[1,2]$ through distinct temperatures,
$$
\limsup\frac{J}{a-b}
\le\left[R_0+\frac{\gamma_L+\gamma_R}{T+5/13}\right]^{-1}
\le\frac{\sqrt{T+5/13}}4.
\tag{2}
$$
This bounds a secant conductance, without assuming differentiability at equilibrium. The right side is independent of $N$. The small-temperature-difference limit comes first. The proof gives neither an $N^{-1}$ current estimate nor a conductivity limit.

## 1. Energy balance and finite Fisher information

Use [Cuneo, Eckmann, Hairer and Rey-Bellet, Theorem 2.13](https://arxiv.org/pdf/1712.09413), with the hypotheses checked in the [source notes](literature.md). There is a unique stationary probability with a smooth nonnegative Lebesgue density $f$ and finite moments of every order. The proof below needs no prior entropy or Fisher information bound and no assumption that $f$ is everywhere positive.

Write $A=p\cdot\nabla_q+F\cdot\nabla_p$ for the Hamiltonian vector field. It is divergence-free with $A\mathcal H=0$. The stationary equation is
$$
-A f+\sum_i\gamma_i[\partial_{p_i}(p_i f)+\tau_i\partial_{p_i}^2 f]=0.
$$
In this note sums over $i$ in bath terms are over $L,R$ only. Stationarity of site energies and of $p_i^2/2$ gives
$$
J=\gamma_L(a-m_L)=\gamma_R(m_R-b),\qquad
c_i:=\mathbb E[p_i F_i]=\gamma_i(m_i-\tau_i).
\tag{3}
$$
Thus $c_L=-J$ and $c_R=J$. Polynomial generator identities follow by smooth energy cutoffs and the finite moments.

For an explicit entropy cutoff, choose smooth $0\le\xi_k(s)\le1$ compactly supported in $(0,\infty)$ increasing pointwise to one there. Let $\Phi_k''(s)=\xi_k(s)/s$ for positive $s$, with $\Phi_k(0)=\Phi_k'(0)=0$. Then $|\Phi_k(s)|\le C_k s$ and
$$
G_k(s)=s\Phi_k'(s)-\Phi_k(s)=\int_0^s\xi_k(y)\,dy\uparrow s.
$$
Use a smooth, nonincreasing cutoff $\chi_R=\chi(\mathcal H/R)$ with values in $[0,1]$, equal to one up to argument one and zero beyond two. Multiply the stationary equation by $\chi_R\Phi_k'(f)$ and use the chain rule. Integrating with respect to Lebesgue measure gives
$$
\sum_i\gamma_i\tau_i\int\chi_R\Phi_k''(f)|\partial_{p_i}f|^2
=\sum_i\gamma_i\int
\left[\chi_R G_k(f)+\Phi_k(f)(-p_i\partial_{p_i}\chi_R+\tau_i\partial_{p_i}^2\chi_R)\right].
$$
The Hamiltonian term vanishes because $A\chi_R=0$. The cutoff derivatives in parentheses are uniformly bounded for $R\ge1$ and supported on $\mathcal H\ge R$. At fixed $k$ the error tends to zero by integrability of $f$. First send $R\to\infty$, then $k\to\infty$, using monotone convergence in the nonnegative main terms.

Define $s_i=(\partial_{p_i} f)/f$ where $f>0$, zero elsewhere. First derivatives of a smooth nonnegative density vanish at its zeros. We have proved
$$
\sum_i\gamma_i\tau_i\mathbb E s_i^2=\sum_i\gamma_i.
\tag{4}
$$
Ordinary integration by parts now gives $\mathbb E[p_i s_i]=-1$ and $\mathbb E[s_i h(q)]=0$ for every square-integrable function of positions. Use energy cutoffs for the first identity and smooth compact tests followed by $L^2$ approximation for the second. All score products are integrable by (4).

## 2. Direction and strictness

Complete squares in (4), using (3), to obtain
$$
\sum_i\gamma_i\tau_i\,\mathbb E(s_i+p_i/\tau_i)^2
=J(1/b-1/a),
\qquad
\sum_i\gamma_i\tau_i\,\mathbb E(s_i+p_i/m_i)^2
=\frac{J[(a-b)-R_0J]}{m_Lm_R}.
\tag{5}
$$
Each $m_i>0$ by absolute continuity. The first equality gives the current direction. For $J=0$ both endpoint equations $\partial_{p_i} f=-p_i f/\tau_i$ hold everywhere by smoothness. The bath terms vanish, leaving $Af=0$. Put $g=e^{\mathcal H/a}f$. Then $Ag=0$ and $\partial_{p_1}g=0$. The commutator $[\partial_{p_j},A]=\partial_{q_j}$ supplies the displacement derivative at that site. Next $[\partial_{q_j},A]=\sum_k(\partial_{q_j}F_k)\partial_{p_k}$ leaves only $W''(q_{j+1}-q_j)\partial_{p_{j+1}}g$ when all derivatives up to $j$ vanish. Since $W''(x)=1+3x^2>0$, induction forces $g$ constant. The canonical law at $a$ has $m_R=a$, contrary to (3) unless $a=b$.

For $a>b$ the contact-only upper bound in (1) also follows strictly from (5). If its right side vanished, the two endpoint scores would be $-p_i/m_i$, implying $c_i=0$ since $\mathbb E[s_i F_i]=0$. Thus $b<m_R<m_L<a$.

## 3. The missing force contribution

Stationarity of functions of $q_i$ gives $\mathbb E[p_i h(q_i)]=0$ by taking primitives of smooth compactly supported $h$ and then approximating in $L^2$. Set $Y_i=F_i-\mathbb E[F_i\mid q_i]$. Thus
$$
\mathbb E Y_i^2=D_i,\quad \mathbb E[p_iY_i]=c_i,\quad\mathbb E[s_iY_i]=0.
$$
For unequal baths $c_i\ne0$, hence $D_i>0$. Also $d_i=m_iD_i-c_i^2>0$. Equality in Cauchy-Schwarz would require that $p_i$ be a function of $q$, impossible for a joint Lebesgue density.

The orthogonal projection of $s_i$ onto the span of $p_i,Y_i$ is $(-D_i p_i+c_i Y_i)/d_i$. Consequently
$$
\mathbb E(s_i+p_i/m_i)^2
=\frac{J^2}{m_i d_i}+
\mathbb E\left(s_i+\frac{D_i p_i-c_iY_i}{d_i}\right)^2.
\tag{6}
$$
Inserting this into (5) gives an exact decomposition of $(a-b)/J$ into $R_0$, the two displayed force terms in (1), and the remaining squares weighted by $\gamma_i\tau_i m_Lm_R/J^2$.

For the specified quartic bonds each remaining square is strictly positive. Suppose one vanishes. On an open rectangular box where $f>0$, write $h(q_i)=\mathbb E[F_i\mid q_i]$. The score equation would give
$$
\partial_{p_i}\log f=-\alpha p_i+\zeta(F_i-h(q_i)),\qquad
\alpha=D_i/d_i,\quad\zeta=c_i/d_i\ne0.
$$
Although $h$ began as a conditional expectation, it has a smooth representative there. Solve the displayed identity for $h$ and fix the other variables on a slice where it holds almost everywhere in $q_i$, using Fubini. Continuity extends the resulting identity throughout the box.

Integrating in $p_i$ gives $\log f=-\alpha p_i^2/2+\zeta(F_i-h(q_i))p_i$ plus a smooth function independent of $p_i$. Substitute in the stationary equation divided by $f$. The coefficient of $p_i^2$ must vanish, so
$$
-\zeta(\partial_{q_i} F_i-h'(q_i))+
\gamma_i(-\alpha+\tau_i\alpha^2)=0.
$$
In particular the other bath contributes no quadratic term, since $F_i-h(q_i)$ is independent of its momentum. But $\partial_{q_i}F_i=-2W''(q_i)-W''(q_j-q_i)$ with $j$ the neighboring site. This depends nontrivially on $q_j$ on every open box. The contradiction proves (1).

## 4. Fixed-size continuity in the bath parameters

The next step uses a high-energy compactness argument in the spirit of [Cuneo et al., §5](https://arxiv.org/pdf/1712.09413). We give details because existence of exponential moments for each set of parameters does not automatically control a sequence of different stationary laws.

For fixed $N$ and every integer $k\ge1$,
$$
\sup_{a,b,\gamma_L,\gamma_R}\mathbb E \mathcal H^k<\infty
\tag{7}
$$
over the given compact ranges. The bound may grow with $N$. Write $H=\mathcal H=|p|^2/2+U_2(q)+U_4(q)$ with the full homogeneous quadratic and quartic position terms. The stationary generator identity for $H^k$, using $p_i^2\le2H$, gives
$$
\sum_i\gamma_i \mathbb E[p_i^2 H^{k-1}]
=\sum_i\gamma_i\tau_i \mathbb E[H^{k-1}+(k-1)p_i^2H^{k-2}]
\le C_k\mathbb E H^{k-1}.
$$
The term with factor $k-1$ is omitted at $k=1$.

If $M_k=\mathbb E H^k$ diverged along a sequence, tilt the corresponding stationary measures by $H^k/M_k$ and push them forward by
$$
Q=qH^{-1/4},\qquad P=pH^{-1/2}.
$$
The origin has no mass under this tilt. These images live in the compact set $|P|^2/2+U_4(Q)\le1$. The tilted mass below any fixed energy vanishes. Also $\mathbb E H^\ell/M_k\to0$ for $0\le\ell<k$ by Hölder's inequality. Any subsequential weak limit is therefore supported on
$$
|P|^2/2+U_4(Q)=1,\qquad P_1=P_N=0.
$$
Indeed the missing quadratic fraction is $H^{-1/2} U_2(Q)$ and the preceding generator identity controls the squared endpoint velocities.

The limit is invariant under the Hamiltonian vector field $A_4=P\cdot\nabla_Q-\nabla U_4(Q)\cdot\nabla_P$. For a smooth compact test $\varphi$, apply stationarity to $\psi(H)H^{k-1/4}\varphi(Q,P)$ with $\psi=0$ near zero and $\psi=1$ above two. This test and its derivatives have polynomial growth at infinity, so localization is valid for each law. Where $H\ge2$ the Hamiltonian part is exactly
$$
H^k A_4\varphi-H^{k-1/2}\nabla U_2(Q)\cdot\nabla_P\varphi
$$
since $AH=0$. Each momentum derivative lowers the growth exponent by $1/2$ by the chain rule on the rescaled compact set. The bath terms are $O(H^{k-1/4})$ uniformly in the parameters. Divide by $M_k$ and pass to the limit to get zero integral of $A_4\varphi$. This implies invariance by composing tests with the complete energy-preserving flow and differentiating. A cutoff equal to one near the compact shell may be inserted.

No invariant probability can have this support. By invariance at rational times and path continuity, almost every orbit would satisfy $P_1=0$ for all times. Then $Q_1$ is constant. Its force equation and injectivity of the cubic bond force imply $Q_2$ is constant. Continue along the chain. The orbit would be a critical point of $U_4$, which by $Q\cdot\nabla U_4(Q)=4U_4(Q)$ forces zero energy. This proves (7).

Consequently stationary laws vary weakly continuously with bath parameters and all polynomial moments converge. To see this, tightness and uniform integrability follow from (7). Transition expectations of bounded continuous tests converge locally uniformly with the parameters. Couple the equations with the same Brownian motions, use continuous dependence for coefficients smoothly cut off at high energy, then remove the cutoff. From a compact set of initial states the probability of reaching energy $R$ before time $s$ is at most $(H(0)+8s)/R$ by the stopped energy identity. Thus any weak limit is invariant at the limiting parameters and uniqueness identifies it.

## 5. An equilibrium estimate using the actual wall pins

As $a,b\to T$ at fixed size, (3) and (1) give $J\to0$ and $m_i\to T$. By (7) and uniqueness, the limiting law is canonical at $T$. To pass to an upper bound on $D_i$ we need only
$$
\limsup D_i\le D_i^{\rm eq}:=
\mathbb E_T\operatorname{Var}_T(F_i\mid q_i).
$$
Indeed $D_i=\inf_h\mathbb E(F_i-h(q_i))^2$ with the infimum over bounded continuous functions by density. Each term converges by (7), so the infimum is upper semicontinuous.

We prove
$$
D_i^{\rm eq}/T\le T+5/13.
\tag{8}
$$
Fix the left endpoint by reflection and put $r=q_2-q_1$, $X=W''(r)=1+3r^2$. Only $W'(r)$ fluctuates in $F_1$ at fixed $q_1$. Remove that bond for a moment. In the quadratic part of the remaining right chain, the minimum stiffness seen at $q_2$ after eliminating the other coordinates is at least $8/5$. For one site it is two, from its pin and wall. For an additional site the recursion is $k\mapsto1+k/(1+k)$ by minimizing the joining spring plus the old effective quadratic energy. This preserves $k\ge8/5$.

Restore the bond. In the conditional Gibbs law of $q_2,\ldots,q_N$ at fixed $q_1$, the position Hessian is at least the right quadratic stiffness matrix plus $X$ on its first diagonal. The omitted quartic Hessians are positive semidefinite. The corresponding diagonal entry of its inverse is at most $1/(X+8/5)$ by the Schur complement. The [Brascamp-Lieb variance inequality, equation (1.3)](https://arxiv.org/pdf/1106.0709) gives
$$
D_1^{\rm eq}/T\le\mathbb E_T\frac{X^2}{X+8/5}.
\tag{9}
$$

We also have
$$
\mathbb E_T[(17/9)r^2+r^4]\le T.
\tag{10}
$$
Indeed the quadratic cost at fixed $r$ with the bond removed is $\kappa r^2/2$ with $\kappa\ge(1/2+5/8)^{-1}=8/9$. This uses the doubled pin on the left and the preceding stiffness on the right. Split the position coordinates into $r$ and variables $z$ along the kernel of the difference map, using the unique quadratic minimizer at each $r$ as origin for $z$. This is an invertible linear change. The total positional energy becomes $W(r)+\kappa r^2/2+G(r,z)$ with $G$ a positive quadratic form in $z$ plus the remaining convex quartic terms. Hence $G$ is jointly convex and even under simultaneous sign reversal.

The marginal density of $r$ is proportional to $\exp[-(W(r)+\kappa r^2/2)/T]\,h(r)$, with $h(r)=\int e^{-G(r,z)/T}\,dz$ even and log-concave. For a direct proof,
$$
(-T\log h)''=\mathbb E[G_{rr}\mid r]-T^{-1}\operatorname{Var}(G_r\mid r)
\ \ge\ \mathbb E[G_{rr}-G_{rz}G_{zz}^{-1}G_{zr}\mid r]\ge0.
$$
Here use Brascamp-Lieb again and positivity of the Schur complement. The quadratic form in $z$ justifies differentiation locally in $r$. Thus $r(\log h)'\le0$. Integrating by parts in the marginal yields $T\ge\mathbb E_T[rW'(r)+\kappa r^2]$, which proves (10).

Finally for $y=r^2\ge0$,
$$
\frac{(1+3y)^2}{13/5+3y}\le \frac5{13}+\frac{17}9y+y^2 .
$$
After clearing the denominator, the difference is $y(3y^2-11y/15+38/585)$, nonnegative because the quadratic has negative discriminant. Together (9) and (10) prove (8). The right endpoint is identical.

In (1) the liminf of each extra resistance term is therefore at least $\gamma_i/(T+5/13)$. This gives the first inequality of (2). The second follows from $\gamma_i^{-1}+\gamma_i/(T+5/13)\ge 2/\sqrt{T+5/13}$ for each endpoint.

## Sources and limits of this comparison

- [Maes, *Elements of nonequilibrium statistical mechanics*, Theorems 3.2 and 3.3](https://fys.kuleuven.be/english/staff/christ/files/pdf/pub/2006/leshouches.pdf) gives the stationary entropy production identity and strict positivity for chains with nondegenerate interactions. The cutoff proof here also permits zeros of the stationary density. The direction of heat flow is known.
- [Dechant and Sasa, *Entropic bounds on currents in Langevin systems*, especially equation (85)](https://arxiv.org/pdf/1803.09447) treats the entropy cost of underdamped heat currents. A contact-only inequality is consistent with that general principle.
- [Ciampini, Rieser, Kiesel and Dechant, equations (33)–(37)](https://arxiv.org/html/2511.22079v1) compare Fisher information with inverse covariance and separate velocity variance and position dependence. Our calculation uses a nonlinear force residual after conditioning on the endpoint position. Orthogonal projection and Fisher bounds are established tools.
- [Bonetto, Lebowitz, Lukkarinen and Olla](https://arxiv.org/abs/0809.0953) study anharmonic crystals with self-consistent stochastic reservoirs also in the interior. Those bulk baths alter the stationary problem compared with the present chain.
- The high-energy method follows the homogeneous scaling and dissipation mechanism of [Cuneo, Eckmann, Hairer and Rey-Bellet](https://arxiv.org/pdf/1712.09413). The compactness argument above only needs parameter-uniform polynomial moments for a fixed number of sites.

This focused search considered stationary entropy production, Fisher information inequalities, boundary Langevin conductance and force correlations. It does not settle priority for (1), (2), or the constant $5/13$. The force estimate uses the exact quartic coefficients and fixed walls. A change of pinning or a bulk thermostat calls for a new argument.
