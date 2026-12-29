# An obstruction at positive diffusive times

**Candidate theorem · 29 December 2026.** Can the initial excess variance disappear as soon as the macroscopic clock starts? This argument rules out one specific form of instantaneous loss for kinetic data. It applies to observations at $s=N^2t$ with $t>0$ fixed. It uses the statistical information in the initial data, so no propagation estimate has to reach that time scale.

Fix the [quartic chain](README.md), both baths at $T_*=3/2$ and both frictions independent of the data. Write $\mu_*=e(T_*)$, $\psi(x)=\sin(\pi x)$ and $J_2=\int_0^1\psi^2=1/2$. Use a family of **fixed** initial profiles parameterized in energy,
$$
 \mu_\theta(x)=\mu_*+\theta\psi(x),\qquad
 T_\theta(0,x)=e^{-1}(\mu_\theta(x)),\qquad |\theta|\le\delta=\mu_*/100 .
$$
All profiles are smooth and bath-compatible. Indeed $\mu_*\le3/2$ and $e'\ge3/4$, so these temperatures lie within $0.02$ of $T_*$. Let $\kappa$ be **any** continuous positive candidate conductivity on $[1,2]$. Denote its maximum over $[1.48,1.52]$ by $\kappa_{\max}$. For each fixed
$$
 0<t\le\frac{1}{100\,\kappa_{\max}}, \tag{A}
$$
consider this extra hypothesis about the kinetic preparation K,
$$
 \sqrt{N}\left(\frac1N\sum_{i=1}^N\psi(x_i)E_i(N^2t)
            -\int_0^1\psi(x)e(T_\theta(t,x))\,dx\right)
 \Rightarrow \mathcal N\left(0,\int_0^1\psi(x)^2 v_G(T_\theta(t,x))\,dx\right). \tag{B}
$$
Here $T_\theta$ evolves by the proposed heat equation and $v_G=T^2e'(T)$ is the equilibrium variance per site including local correlations.

**Conclusion.** At each such fixed $t$, (B) can hold along the full sequence for at most a Lebesgue-null set of $\theta$. There is an explicit two-threshold error lower bound on every subset of positive measure. No macroscopic limit has to be assumed for this impossibility. If the proposed energy law of large numbers holds, a second result bounds the averaged variance itself from below.

This rules out a fluctuation model that substitutes only the equilibrium variance at the current temperature. The [three heat-law tests](README.md#three-tests-of-one-law) are compatible with that model failing. A nonlocal covariance, a different centering on the fluctuation scale or a non-Gaussian law could all invalidate (B). The argument leaves both the validity of (B) for G and the difference between G and K at this time unresolved. It does not settle the single parameter $\theta=0$.

## 1. Information carried by the initial velocities

Write $x_i=i/(N+1)$, $\mu_i=\mu_\theta(x_i)$ and $g_i=\partial_\theta\mu_i=\psi(x_i)$. Initially $q=0$ and $p_i=\sqrt{2\mu_i}Z_i$ with independent standard normal $Z_i$. The normalized derivative of the log density and its variance are
$$
 S_N=\frac1{\sqrt N}\sum_i\frac{g_i}{2\mu_i}(Z_i^2-1),\qquad
 I_N(\theta)=\frac1N\sum_i\frac{g_i^2}{2\mu_i^2}
 \longrightarrow I(\theta)=\int_0^1\frac{\psi(x)^2}{2\mu_\theta(x)^2}\,dx.
$$
The convergence is uniform with a positive limiting minimum. This uses $\operatorname{Var}(Z_i^2)=2$. The Brownian paths have the same law for every $\theta$. All observations use a common rule applied to the initial data and these paths. The elapsed time can depend on $N$. Neither the rule nor the baths may receive $\theta$ as extra input. These formulas and the next two estimates also work for any smooth one-parameter family $\mu_\theta$ bounded away from zero on a compact parameter range, with $g_i=\partial_\theta\mu_i$ and positive limiting information.

The underlying statistical principles have a long history in [superefficiency and fluctuation–response theory](literature.md#information-and-fluctuations). Here are two consequences. The second applies even if a macroscopic limit
has yet to be proved.

### Averaged variance under a law of large numbers

Let $Y_N$ be an observed scalar, for example
$N^{-1}\sum_i \psi(x_i)E_i(N^2t)$. Suppose $Y_N$ converges in probability
for almost every $\theta$ to a bounded Lipschitz function $m(\theta)$.
For any smooth weight $w\ge0$ compactly supported in the parameter interval,

$$
\liminf_{N\to\infty}\int w(\theta)N\operatorname{Var}_\theta(Y_N)\,d\theta
\ \ge\ \int w(\theta)\frac{m'(\theta)^2}{I(\theta)}\,d\theta. \tag{1}
$$

To prove this, clip $Y_N$ to a fixed bounded interval containing the range
of $m$. Denote the result by $X_N$ and its mean by $b_N(\theta)$.
Clipping decreases variance by the independent-copy formula. Also
$b_N\to m$ almost everywhere and the $b_N$ are uniformly bounded. The
derivative of the expectation of a bounded statistic can be taken under
the finite-dimensional Gaussian integral by domination at each fixed $N$.
Consequently

$$
b_N'=\sqrt N\,\operatorname{Cov}_\theta(X_N,S_N),\qquad
N\operatorname{Var}_\theta(Y_N)\ge 2a b_N'-a^2 I_N
$$

for any real $a$. This follows by expanding the variance of
$\sqrt N X_N-a S_N$. Take $a$ to be any smooth function of $\theta$,
multiply by $w$, and integrate the first term by parts. Dominated
convergence and another integration by parts give the limiting lower
bound $\int w(2a m'-a^2I)$. Approximate $m'/I$ in $L^2(wI\,d\theta)$
by smooth functions to obtain (1). No control of rare high-energy
realizations beyond the law of large numbers is required.

### A two-threshold bound without moment assumptions

Suppose $m$ has lower slope $A>0$, meaning
$m(\theta')-m(\theta)\ge A(\theta'-\theta)$ whenever $\theta'>\theta$.
Write $I_{\max}=\sup I(\theta)$. Let $V_\theta$ be any measurable family
with $0<V_\theta\le V_{\max}$, and suppose that

$$
A>\sqrt{I_{\max} V_{\max}}. \tag{2}
$$

Let $F_{N,\theta}$ be the distribution function of $\sqrt N(Y_N-m(\theta))$,
and $\Phi$ the standard normal distribution function. Fix $h>0$, put
$z=hA/2$, and define an error involving only two bounded tests,

$$
d_N(\theta)=\max_{y=\pm z}
|F_{N,\theta}(y)-\Phi(y/\sqrt{V_\theta})|.
$$

For every measurable set $J$ of parameters with positive Lebesgue
measure,

$$
\liminf_N\frac1{|J|}\int_J d_N(\theta)\,d\theta
\ \ge\ \Phi\!\left(\frac{hA}{2\sqrt{V_{\max}}}\right)
-\Phi\!\left(\frac{h\sqrt{I_{\max}}}{2}\right)>0. \tag{3}
$$

In particular, convergence to the proposed centered normal law cannot
hold along the full sequence on any positive-measure set. We do not
claim that the error at each individual parameter stays bounded below
for every sufficiently large $N$.

**Proof.** Compare the two inputs at $\theta$ and
$\theta'=\theta+h/\sqrt N$ when both are admissible. Under the first
law put $d_i=(\mu_{\theta'}(x_i)-\mu_i)/\mu_i$. The log likelihood
ratio of the second to the first is

$$
\ell_N=\tfrac12\sum_i\left[-\log(1+d_i)+
                          \frac{d_i}{1+d_i}Z_i^2\right]
=hS_N-\tfrac12 h^2 I_N+o_P(1).
$$

Indeed $d_i=hg_i/(\mu_i\sqrt N)+O(N^{-1})$ uniformly, by smoothness
on the compact temperature range. The expectation of each summand
is $-d_i^2/4+O(|d_i|^3)$, and the variance of the total centered
remainder is $O(N^{-1})$ by independence. Along any sequence of
parameters converging to $\theta_0$, the triangular-array central limit
theorem gives $S_N\Rightarrow\mathcal N(0,I(\theta_0))$. The sum of
third absolute moments of the normalized summands is $O(N^{-1/2})$.

For total variation defined by the supremum over events, the input
distance is $\mathbb E_\theta(1-e^{\ell_N})_+$. The integrand is
bounded and continuous. Integrating the limiting normal on
$\ell<0$ gives $2\Phi(h\sqrt{I(\theta_0)}/2)-1$. The convergence
to $2\Phi(h\sqrt{I(\theta)}/2)-1$ is uniform by compactness and
the same argument along subsequences.

A common randomized observation cannot increase that distance. Consider
the event $Y_N\le m(\theta)+z/\sqrt N$. Under $\theta$ its probability
is at least $\Phi(z/\sqrt{V_{\max}})-d_N(\theta)$. Under $\theta'$ the
threshold in centered units is at most $-z$, giving the upper bound
$\Phi(-z/\sqrt{V_{\max}})+d_N(\theta')$. Subtracting and comparing
with the input distance yields

$$
d_N(\theta)+d_N(\theta')\ge
2\Phi(z/\sqrt{V_{\max}})-2\Phi(h\sqrt{I_{\max}}/2)-o(1)
$$

uniformly. Integrate over $\theta\in J$ with $\theta'\in J$. Its
measure tends to $|J|$ by continuity of translations in $L^1$ applied
to the indicator of $J$. Each error integral is at most $\int_J d_N$.
This proves (3), including its almost-everywhere consequence by bounded
convergence on any putative set of successful parameters.

## 2. The first sine mode retains enough sensitivity

Let $u=e(T)$, $F=K\circ e^{-1}$, where $K'=\kappa$ as in the [model](README.md). Use the bounded energy solution of
$$
 \partial_t u=\partial_{xx}F(u),\qquad u(t,0)=u(t,1)=\mu_*.
$$
We use the usual weak form with $F(u)-F(\mu_*)\in L^2(0,t;H^1_0)$, $u_t\in L^2(0,t;H^{-1})$, and the prescribed initial trace. Classical solutions also suffice. On the energy interval corresponding to $[1,2]$, $F'$ is bounded above and away from zero. Thus $u-\mu_*$ is also in $L^2(0,t;H^1_0)$. Testing above and below the constant extremes of the initial and boundary data by the corresponding one-sided truncations of $u$ proves $\mu_*-\delta\le u\le\mu_*+\delta$. Indeed the squared excess has nonpositive derivative by positivity of $F'$. The tests are justified by time averaging in the energy class.

Write $m(\theta)=\int_0^1\psi(x)u_\theta(t,x)\,dx$. For $\theta'>\theta$ set $z=u_{\theta'}-u_\theta$ and $B=F(u_{\theta'})-F(u_\theta)$. Then $B=a z$ for a measurable coefficient with $0<c\le a\le L=\frac43\kappa_{\max}$, by $e'\ge3/4$. Use the continuous divided difference, including on the diagonal. The key estimate is
$$
 J_2 e^{-\pi^2 L t}(\theta'-\theta)\le
 m(\theta')-m(\theta)\le J_2(\theta'-\theta). \tag{4}
$$

For ordered solutions, (4) follows immediately by integrating $-\pi^2\int\psi B$ as the derivative of $\int\psi z$. Here is a dual argument that proves the bound directly for energy solutions. Take smooth approximations $a_n\in[c,L]$ converging to $a$ in spacetime $L^2$, by extension and convolution. Solve the linear backward problem with zero boundary values,
$$
 \partial_s w_n+a_n\partial_{xx}w_n=0,\qquad w_n(t)=\psi.
$$
For smooth strictly positive coefficients this is an ordinary uniformly parabolic Dirichlet problem after reversing time. The terminal sine has zero trace and vanishing second derivative at the ends. Comparison against $e^{-\pi^2 L(t-s)}\psi$ and $\psi$ gives
$$
 e^{-\pi^2 L(t-s)}\psi\le w_n(s)\le\psi.
$$
In reversed time the first function is a subsolution because $a_n\le L$ and the second a supersolution because $a_n\ge0$. Multiplying the reversed equation by $-\partial_{xx}w_n$ and integrating gives
$\int_0^t\|\partial_{xx}w_n\|_2^2 ds\le\|\psi'\|_2^2/(2c)$.
Testing the difference equation with $w_n$ yields
$$
 \int z(t)\psi-\int z(0)w_n(0)
   =\int_0^t\!\!\int z(a-a_n)\partial_{xx}w_n.
$$
The right side vanishes by boundedness of $z$ and the uniform energy estimate. Since $z(0)=(\theta'-\theta)\psi$, the barriers give (4). No differentiability of $\kappa$ is needed. With an arbitrary smooth compactly supported terminal test of absolute value at most one the same argument gives $\|z(t)\|_1\le\|z(0)\|_1$ by the maximum principle and duality. The variance in (B) therefore depends continuously on $\theta$ by smoothness of $v_G\circ e^{-1}$ on the compact energy range.

## 3. Closing the gap

Put $\mu_\pm=\mu_*\pm\delta$. By [the static bound](static.md#2-variance-separation-by-scaling-and-convexity), $v_G(T)\le4e(T)^2/3$. Use
$$
 I_{\max}\le\frac{J_2}{2\mu_-^2},\qquad
 V_{\max}=\frac43 J_2\mu_+^2,\qquad
 \frac{\sqrt{I_{\max} V_{\max}}}{J_2}
 \le\sqrt{\frac23}\frac{101}{99}<\frac56.
$$
Under (A) the lower slope in (4) divided by $J_2$ is at least $1-\pi^2/75>13/15$. This proves (2) with $A=13J_2/15$. In particular for $h=2/\sqrt{I_{\max}}$ the lower bound in (3) is at least $\Phi(26/25)-\Phi(1)>0$, using $(13/15)/(5/6)=26/25$. This proves the claim about (B). Under the macroscopic law of large numbers (1) gives an averaged lower bound at least $(26/25)^2 V_{\max}\int w$, which also exceeds the proposed average for nonzero $w$. The two-threshold argument avoids any need to exchange variance and weak limits.

The constants are conservative. For instance $e^{-\pi^2 L t}>\sqrt{2/3}\,\mu_+/\mu_-$ alone suffices for strict separation, with different thresholds. A single parameter value can be exceptional. The null set is allowed to depend on $t$ and the candidate conductivity.

## 4. What to test instead

For comparison, linearize a **hypothetical** fluctuating heat equation at a flat temperature with diffusivity $d=\kappa(T_*)/e'(T_*)$. If its first mode is a stationary-variance Ornstein–Uhlenbeck process apart from the choice of initial fluctuations, the variance from K would be
$$
 J_2\big[v_G(T_*)+(v_K(T_*)-v_G(T_*))e^{-2\pi^2 d t}\big].
$$
This follows by solving the scalar linear stochastic equation with decay $\pi^2 d$ and invariant variance $J_2v_G(T_*)$. It retains a contribution from the initial condition and avoids the instantaneous reset in (B). It is a testable comparison model. The microscopic quartic dynamics have not been shown to produce this process.
