# Equal energy, unequal fluctuations

**Candidate proof · 29 December 2026.** In the [pinned quartic chain](README.md) the two preparations agree in bulk energy at the scale of the law of large numbers. There is a gap in fluctuation variance at *every* temperature. This calculation does not use a conductivity or a long-time assumption.

Let $x_i=i/(N+1)$, $T_i=T_0(x_i)$ for a fixed Lipschitz profile in $[1,2]$, and $\beta_i=1/T_i$. Let $E_i$ denote the local energy, assigning each wall bond fully to the adjoining site. Put

$$
Y_N(\phi)=N^{-1/2}\sum_{i=1}^N\phi(x_i)[E_i-e(T_i)].
$$

For either preparation and every fixed finite collection of piecewise Lipschitz real tests with finitely many jumps, we propose joint convergence to a centred Gaussian family with covariance

$$
\int_0^1 \phi(x)\psi(x)\,v(T_0(x))\,dx,\qquad
v_G(T)=T^2e'(T),\qquad v_K(T)=2e(T)^2.
$$

The subscripts denote local Gibbs and kinetic preparations. Our main inequalities are

$$
\frac34 T\le e(T)\le T,\qquad e'(T)\ge\frac34,\qquad
v_K(T)-v_G(T)\ \ge\ \frac38 T^2. \tag{1}
$$

In particular both empirical energies, divided by $N$, converge against these tests to the same deterministic profile $e(T_0)$. Individual microscopic energies need not coincide. The Gaussian variances concern one sample of **total local energy**, including the pin and bond contributions.

## 1. The homogeneous pressure

Write $W(z)=z^2/2+z^4/4$. For positive inverse temperatures $a,b$ let

$$
K_{ab}(x,y)=\exp[-aW(x)/2-(a+b)W(y-x)/2-bW(y)/2].
$$

Use this kernel on $L^2(\mathbb R,dx)$. On every compact positive parameter interval it is smooth, indeed locally analytic, in Hilbert–Schmidt norm. The same integrable quartic tail with a polynomial factor dominates the differentiated kernels. The diagonal operator $K_{aa}$ is compact, self-adjoint and positivity improving. Its top eigenvalue $\lambda_a$ is simple, strictly positive and strictly dominates the moduli of the remaining eigenvalues. This follows from the compact positive-kernel theorem or directly by applying the variational inequality to the absolute value of an extremizer. Strict positivity of the kernel forces constant sign in the equality case. Two orthogonal nonnegative extremizers are impossible, and equality for a negative eigenvalue is impossible too.

Let $u_a$ be the positive unit eigenvector. On a compact positive interval the normalized spectral gap is uniformly positive by continuity. The eigenpair is locally analytic by integrating the resolvent around the isolated eigenvalue and normalizing the projected vector with the positive sign. Define

$$
f(a)=\tfrac12\log(2\pi/a)+\log\lambda_a,\qquad
e(T)=-f'(1/T).
$$

For a constant inverse temperature, integrating the momenta and inserting the kernel for every internal bond gives the per-site limit $f(a)$ of $\log Z_N(a)/N$. The two exterior vectors before normalization are $\exp[-3aW/2]$. They supply the full wall energy and the missing half pin at each end. The constant-temperature product converges after scaling to the rank-one projection, with exponentially small remainder in the number of bonds. This also justifies convergence of the first two derivatives per site. For clarity, in a sufficiently small complex disk at a real $a$ the continued eigenvalue stays isolated and the spectral complement divided by it has powers bounded by $Cq^N$, $q<1$, using a common contour. The exterior coefficient stays nonzero by continuity. Thus the per-site log differs analytically from $f$ by $O(1/N)$ there, and Cauchy estimates apply. In particular $e$ is the bulk canonical energy and $f''(1/T)=T^2e'(T)$.

## 2. Variance separation by scaling and convexity

At finite constant temperature decompose the total potential as $A(q)+B(q)$ with the quadratic part $A$ and quartic part $B$, including both walls. Write $\langle\cdot\rangle$ for expectation at this temperature and $e_N=\langle\mathcal H\rangle/N$. Integration by parts gives $2\langle A\rangle+4\langle B\rangle=NT$. Set $x=\langle A\rangle/(NT)\in[0,1/2]$. Including the momenta gives

$$
e_N/T=3/4+x/2.
$$

Scale $q=T^{1/4}y$. The law of $y$ is proportional to $\exp[-B(y)-A(y)/\sqrt T]$. Differentiate $\langle A(q)\rangle=\sqrt T\,\mathbb E A(y)$ under that density. This gives

$$
e_N'=\frac34+\frac{x}{4}+\frac{\operatorname{Var}(A)}{4NT^2}.
$$

The [Brascamp–Lieb variance inequality](https://arxiv.org/pdf/1106.0709) applies to the smooth strongly convex potential $(A+B)/T$. Its Hessian is at least $A''/T$ as a quadratic form. Since $A'$ is linear,

$$
\operatorname{Var}(A)\le T\langle\nabla A^\top (A'')^{-1}\nabla A\rangle
=2T\langle A\rangle .
$$

Consequently $3/4\le e_N'\le 3/4+3x/4$. For a Gaussian kinetic preparation with the same finite mean $e_N$ per site, the total energy has variance $2Ne_N^2$. The canonical total has variance $NT^2e_N'$. Their variance difference per site divided by $T^2$ is at least

$$
2(3/4+x/2)^2-(3/4+3x/4)=3/8+3x/4+x^2/2.
$$

Pass to the homogeneous limit. This gives (1) for the actual kinetic preparation, which uses $e(T)$ at each site. The same bounds give a useful scale-free version,
$$
 v_G(T)\le\frac43 e(T)^2,\qquad v_K(T)=2e(T)^2.
$$
Indeed $\frac43(3/4+x/2)^2-(3/4+3x/4)=x/4+x^2/3\ge0$. This permits the [snapshot decision rule](snapshot.md) to normalize by the observed energy.

## 3. A transfer estimate for varying temperatures

We need the log partition function to accuracy $o(1)$ after subtracting explicit bulk and endpoint terms. This is stronger than knowing the pressure to $o(1)$ per site. Define

$$
A_{ab}=K_{ab}/\sqrt{\lambda_a\lambda_b},\qquad
h_a(x)=e^{-3aW(x)/2}/\sqrt{\lambda_a},\qquad c(a)=\log\langle h_a,u_a\rangle .
$$

Here $A_{ab}$ denotes an operator, distinct from the quadratic potential above. For any inverse-temperature array $a_1,\ldots,a_N$ the local Gibbs partition function factors exactly as

$$
Z_N(\mathbf a)=e^{\sum_i f(a_i)}
\langle h_{a_1},A_{a_1a_2}\cdots A_{a_{N-1}a_N} h_{a_N}\rangle.
$$

Suppose the parameters lie in a fixed compact positive interval, $\sum_i d_i=O(1)$ and $d=\max_i d_i\to0$ for $d_i=|a_{i+1}-a_i|$. Then

$$
\log Z_N(\mathbf a)=\sum_i f(a_i)+c(a_1)+c(a_N)+O(d+q^{N-1}) \tag{2}
$$

for a uniform $q<1$. Constants may depend on the compact interval and the variation bound.

To see this, decompose each space along $u_{a_i}$ and its orthogonal complement. The leading scalar of $A_{ab}$ equals $1+O(|b-a|^2)$ since $\langle u_a,A_{ab}u_b\rangle$ is smooth, symmetric under exchange of $a,b$ and identically one on the diagonal. Both first derivatives vanish there. The off-diagonal blocks have norm $O(|b-a|)$. The complementary block has norm at most $q<1$ for all sufficiently small steps by the gap. Each whole operator has norm at most $1+C|b-a|$, so all partial products are bounded by $\exp(C\sum d_i)$.

Multiply from the right and denote the current leading coordinate and orthogonal vector by $z_i,w_i$. Iteration gives

$$
\|w_i\|\le C(q^{N-i}+d),\qquad
|z_i-z_{i+1}|\le C(d_i^2+d_i(q^{N-i-1}+d)).
$$

Their summed effect on the leading coordinate is $O(d)$. The end overlaps are positive and uniformly bounded away from zero. Taking the log proves (2). For any bounded total variation, even if the maximum jump need not be small, the norm product alone gives the upper bound $\log Z_N(\mathbf a)\le\sum_i f(a_i)+C$.

## 4. Gaussian tests and blocks

For Gibbs data and real coefficients $b_i$, the moment generating function of $\sum b_i(E_i-e(T_i))$ is the ratio $Z_N(\boldsymbol\beta-\mathbf b)/Z_N(\boldsymbol\beta)$ times $\exp[-\sum_i b_i e(T_i)]$. Whenever $\max|b_i|\to0$, $\sum b_i^2=O(1)$ and $\mathbf b$ has bounded total variation, (2) applies to both arrays, including when the largest jump is bigger than $1/N$. The endpoint changes vanish. Taylor expansion with a uniform third-derivative bound gives

$$
\log\mathbb E\exp\!\left[\sum b_i(E_i-e(T_i))\right]
=\frac12\sum b_i^2 v_G(T_i)+o(1). \tag{3}
$$

The cubic error is at most $C(\max|b_i|)\sum b_i^2$. In the kinetic law $E_i=e(T_i)Z_i^2$ for independent standard Gaussians $Z_i$. The same formula with $v_K$ follows from the elementary moment generating function $(1-2b_i e(T_i))^{-1/2}$. All statements concern real arguments near zero, so no analytic approximation of the inhomogeneous product is needed.

Apply (3) to linear combinations of tests with $b_i=\phi(x_i)/\sqrt N$ and use Riemann sums. This proves the joint Gaussian claim. Uniform exponential moments on a real neighborhood give convergence of any fixed moments. The same argument gives two useful consequences.

**Blocks.** For any fixed number of disjoint consecutive blocks $I$ of lengths $m_I\to\infty$, write $Z_I=m_I^{-1/2}\sum_{i\in I}(E_i-e(T_i))$. Formula (3) applied to $b_i=\sum_I t_I 1_{i\in I}/\sqrt{m_I}$ gives independent Gaussian limits along any subsequence where each block average of $v(T_i)$ converges. The variances are those respective limits. This conclusion includes adjacent blocks. For example $\mathbb E Z_I^2=m_I^{-1}\sum_{i\in I}v(T_i)+o(1)$ and $\operatorname{Cov}(Z_I^2,Z_J^2)=o(1)$ uniformly over disjoint blocks with growing minimum length. If uniformity failed one could extract a violating subsequence, then extract convergent averages by compactness and apply the moment conclusion.

**All partial sums.** Linearly interpolate $N^{-1/2}\sum_{i\le k}(E_i-e(T_i))$ at points $k/N$. The limit in $C[0,1]$ is Brownian motion evaluated at the clock $\int_0^x v(T_0(y))\,dy$. For a block of any length $m\ge1$ the moment generating function at $b_i=\pm c_*1_{i\in I}/\sqrt m$ is uniformly bounded for sufficiently small fixed $c_*>0$. Use the upper norm estimate after (2), the unperturbed denominator (2), and the Taylor remainder of order two. This yields $\mathbb E|\sum_{i\in I}(E_i-e(T_i))|^4\le C m^2$. For two points within one grid cell the fourth moment of an interpolated increment is bounded by $C N^2|x-y|^4\le C|x-y|^2$. For other pairs split into two partial cells and one grid-aligned block. This gives the same $C|x-y|^2$ bound and hence tightness. Finite-dimensional convergence follows by (3) on disjoint blocks, with any rounding error negligible by the single-site fourth moment.

These are statements about initial data. Extending them to positive times requires a dynamical estimate.
