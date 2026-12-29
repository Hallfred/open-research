# Numerical bounds on the initial energy and fluctuation gap

**Candidate certificate · 29 December 2026.** These are equilibrium
transfer calculations for the pinned quartic chain, before any bath
evolution. All temperatures and energies are in the dimensionless units
of the model. The comparison fixes the same macroscopic mean energy in
both preparations.

Each entry in the table is the **lower** endpoint of a closed interval.
Add $10^{-15}$ to obtain its upper endpoint. The Gibbs column is the
limiting variance of the total energy divided by the number of sites,
including spatial covariances. The final column is the difference of the
two limiting variances, computed before decimal rounding.

| $T$ | Energy per site | Gibbs | Kinetic only | Excess variance |
|---:|---:|---:|---:|---:|
| 1 | 0.891878070777374 | 0.850483263024769 | 1.590892986267142 | 0.740409723242373 |
| 1.5 | 1.312871543696619 | 1.878369722182730 | 3.447263380496688 | 1.568893658313958 |
| 2 | 1.727623352234865 | 3.299244888049091 | 5.969364894374468 | 2.670120006325376 |

Run from `problems/thermal-memory` with Python 3.10 or newer. The
[replay](verification/certificate.py) and [checks](verification/test_certificate.py)
use only the standard library.

```bash
python3 -m verification.certificate
python3 -m unittest verification.test_certificate
```

## 1. Target quantities

Let $W(x)=x^2/2+x^4/4$ be both the pin and bond potential, and put

$$
\Phi(x,y)=\tfrac12 W(x)+W(x-y)+\tfrac12 W(y),\qquad
K_\beta(x,y)=\exp[-\beta\Phi(x,y)].
$$

At real $\beta=1/T>0$, this kernel defines a self-adjoint Hilbert–Schmidt
operator on $L^2(\mathbb R,dx)$. Write $\lambda$ for its largest
eigenvalue and $p(\beta)=\log\lambda$. Strict positivity of the kernel
makes the leading eigenvalue simple and dominant. Including the Gaussian
momenta gives $f(\beta)=p(\beta)+\tfrac12\log(2\pi/\beta)$. We seek

$$
e(T)=T/2-p'(\beta),\qquad
\sigma_G^2(T)=T^2/2+p''(\beta),\qquad
\sigma_K^2(T)=2e(T)^2.
$$

The [transfer-limit argument](static.md#1-the-homogeneous-pressure) justifies the first two identities for the fixed ends. The analytic endpoint amplitude for the leading projection is nonzero near each real parameter, so taking the first two derivatives commutes with the per-site limit.

The last expression follows from independent Gaussian momenta with
variance $2e(T)$ and zero initial displacements. In particular,
$\sigma_K^2-\sigma_G^2$ measures a difference already present at
initialization. No persistence time follows from this calculation.

## 2. A continuum trial and four integrals

Take mesh $h=1/D$ with $D=40$, indices $|i|\le M=6D$ and nodes
$x_i=ih$. Write $K=K_\beta$. Select an even nonnegative array $a_i$
with maximum one. The trial vector in the continuum is

$$
v(x)=h\sum_{i=-M}^M a_i K(x,x_i).
$$

The positive power iteration in the replay only chooses the array.
Even a poorly converged iterate would define a valid trial. Accuracy
is measured by its residual on the continuum.

The required scalars are

$$
m_0=\langle v,v\rangle,\qquad
m_1=\langle v,Kv\rangle,\qquad
m_2=\|Kv\|^2,\qquad
H=\|K\|_{\rm HS}^2.
$$

With $B_{ij}=h K(x_i,x_j)$, $u=Ba$ and $w=Bu$, replacing every integral
by the finite trapezoidal sum gives $h\,u^\top u$, $h\,u^\top w$,
$h\,w^\top w$ and $\sum_{ij} B_{ij}^2$, respectively. Each quantity
has absolute quadrature error below $10^{-45}$ by the following argument.

### A conditional one-variable bound

All real inverse temperatures used here are in $[2/5,11/10]$.
After expanding the two copies of $v$, each integrated vertex lies
between two neighbors, possibly coincident. Conditional on their real
positions $a,b$, the factors involving that vertex multiply to

$$
F(x)=\exp[-\beta(W(x)+W(x-a)+W(x-b))].
$$

For $|s|\le 1/2$ one has
$\Re W(u+is)\ge u^2/8-7/64$ by expansion. Thus
$|F(x+is)|\le 2e^{-x^2/20}$ and its line integral in absolute value
is at most $2\sqrt{20\pi}<16$. The bound is independent of the neighbors.
The real-line trapezoidal theorem of
[Trefethen and Weideman, Theorem 5.1](https://people.maths.ox.ac.uk/trefethen/sirev56-3_385.pdf)
bounds the infinite-mesh error by

$$
\frac{32}{e^{\pi/h}-1}\le\frac{32}{e^{120}-1}.
$$

Equivalently, apply Poisson summation to this rapidly decreasing
function and shift contours by $\pm i/2$ to bound the Fourier modes
at frequencies $2\pi j/h$ by $16e^{-\pi|j|/h}$. The vertical parts
of the contours vanish by the same Gaussian majorant.

For the omitted nodes $|x|>6$, monotonicity of $e^{-\beta W(x)}$ for
positive $x$ and the tangent line to $W$ at 6 give the additional bound

$$
2\int_6^\infty e^{-2W(x)/5}\,dx
\le \frac{2e^{-2W(6)/5}}{(2/5)W'(6)}.
$$

Here $W(6)=342$ and $W'(6)=222$. Together the two errors are below
$10^{-50}$, using $e^{120}>10^{52}$ as checked by a finite positive sum.

### From one to three variables

Replace the integrals one at a time. After bounding the error for the
chosen variable, the other integrated variables retain their full pin
weights, as each bond kernel contributes half a pin at each endpoint.
Remaining real bond and fixed-end factors are at most one. Both the
integral and the mesh sum of one pin weight are below 5, using
$\int e^{-x^2/5}\,dx=\sqrt{5\pi}<4$ and allowing an extra $h$ for
the mesh. For an integral with $k\le3$ variables, the error is at most
$k5^{k-1}10^{-50}$ for each fixed pair of trial indices. Each of the two
trial sums contributes at most $(2M+1)h<13$. This gives
$13^2\cdot3\cdot5^2\cdot10^{-50}<10^{-45}$. The Hilbert–Schmidt
integral has two variables, no trial sums and a repeated bond. The
same estimate covers it.

## 3. Isolating the leading eigenvalue

Let $R=m_1/m_0$ and $v_{\rm err}=m_2/m_0-R^2$. The replay computes
outward bounds for these quantities. It checks a lower endpoint
$L\le R$ with $L>1$ and

$$
H<L^2+(L-1/2)^2.
$$

The variational principle gives $\lambda\ge R$. Since $H$ is the sum
of squared eigenvalues, every other eigenvalue has absolute value
below $b=L-1/2$. In particular the leading spectral gap exceeds $1/2$.
We need no assumption of a positive semidefinite kernel.

The polynomial $(t-\lambda)(t-b)$ is nonnegative on the spectrum.
Its expectation in the state $v/\|v\|$ gives
$(\lambda-R)(R-b)\le v_{\rm err}$, hence

$$
R\le\lambda\le R+2v_{\rm err}.
$$

This is a direct use of [Temple's bound, equation (2.3) in Zhu,
Argentati and Knyazev](https://arxiv.org/pdf/1207.3240). The calculation
uses the upper endpoint for $m_2$, the lower endpoint for $m_0$ and
subtracts $L^2$ for an upper bound on $v_{\rm err}$.

**Uniform check.** In fact the modulus gap exceeds $1/2$ everywhere on $[1/2,1]$. Both $H$ and $\lambda$ are nonincreasing in $\beta$, by pointwise comparison of the squared kernel for $H$ and the variational characterization on nonnegative vectors for $\lambda$. The test `test_uniform_gap` uses the subdivision $1/2,2/3,5/6,1$. On each interval $[a,b]$ it verifies $H_{\rm upper}(a)<l^2+(l-1/2)^2$ for a lower bound $l>1$ on $\lambda(b)$. Every remaining modulus is thus below $l-1/2$ throughout that interval. This finite check is separate from the three derivative enclosures.

## 4. Differentiating with a controlled remainder

For each tested central $\beta\in[1/2,1]$ passing §3, use a disk of radius
$r=1/256$ in inverse temperature. The kernel is analytic in
Hilbert–Schmidt norm there by domination. For $|z|\le r$,

$$
|K_{\beta+z}-K_\beta|
\le |z|\Phi e^{-3\Phi/8}
\le 3|z|e^{-\Phi/4}
$$

because $\sup_{u\ge0}u e^{-u/8}=8/e<3$. As
$\Phi(x,y)\ge(x^2+y^2)/4$, the $L^2(dx\,dy)$ norm of $e^{-\Phi/4}$
is at most $\sqrt{8\pi}<6$. Thus the operator perturbation is below
$18r<1/8$.

The circle of radius $1/8$ about the real leading eigenvalue lies
at distance $1/8$ from the unperturbed spectrum by §3. The unperturbed
resolvent on that circle has norm at most 8. The Neumann series ensures
the circle stays in the resolvent set. Its contour projection remains
analytic and rank one by continuity, producing one analytic eigenvalue
inside the circle. On the real diameter this is the leading eigenvalue
by the norm perturbation bound and the original gap. Since
$\lambda>1$, the logarithm extending the real branch satisfies

$$
|p(\beta+z)-p(\beta)|\le\sum_{j\ge1}\frac{(1/8)^j}{j}\le 1/7.
$$

Consequently the $j$th Taylor coefficient for $j\ge1$ has modulus at most
$1/(7r^j)$. With $t=10^{-13}$ approximate $p'$ and $p''$ by the centered
first and second differences using $\beta-t,\beta,\beta+t$. The odd
terms from degree three and the even terms from degree four give
the respective absolute remainder bounds

$$
\frac{t^2}{7r^3(1-(t/r)^2)},\qquad
\frac{2t^2}{7r^4(1-(t/r)^2)}.
$$

All three function values enter with their unfavorable interval
endpoints before adding these errors.

## 5. Integer replay and checks

Write $s=2^{200}$ and $w_i/s$ for a directed approximation to
$\exp[-\beta W(ih)/2]$, through displacement $2M$. For exponent
$x\ge200$, zero and $1/s$ are valid endpoints for $e^{-x}$. Otherwise
take alternating Taylor sums of orders 51 and 50 at $x/256$.
Round outward to multiples of $1/s$ and square eight times with directed
rounding at every step. Capping the upper endpoint at one is valid.

The matrix entries are enclosed by $w_i w_j w_{|i-j|}^2/(Ds^4)$
with the corresponding sign of rounding. For either direction, all
subsequent sums and products defining the four discrete quantities
have nonnegative terms. The input array is identical in both directions.
Its integer entries are divided by their largest value. The implementation
uses even symmetry to sum positive and negative displacements. There is
no circular wrap. The trial iteration uses 96-bit truncation and
32 steps. No precision guarantee for the iteration is needed.

After the spectral bound, round outward on a $10^{-54}$ grid.
For $1<x<2$, put $y=(x-1)/(x+1)$. The log bounds use
$2\sum_{j=1,3,\ldots,121} y^j/j$ with tail in
$[0,2y^{123}/(123(1-y^2))]$, then round outward on the same grid.

The tests include a positive-series check independent of the alternating
exponentials, a dense signed-index matrix calculation, exact inequalities
for the error budget and all twelve printed cells. Repeating the replay
at $D=44$ with derivative step $10^{-14}$ gave overlapping intervals.
Agreement under refinement checks implementation sensitivity. The
continuum errors are controlled by the estimates above. These bounds
concern the initial laws only. They do not address convergence rates
under the nonlinear bath dynamics.
