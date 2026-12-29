# Paired positive vectors for honeycomb entropy

**Candidate bound · 29 December 2026.** For the [unit-activity model](proof.md)
with free boundaries, natural logarithms and normalization per vertex, the
local calculation gives

    0.58170036637956956596236307591342446927 ≤ h
                                         ≤ 0.58170036637956956596236307591342472882.

The [degree-13 interval](filtered/README.md) is about 530.34 times as wide
as this one, whose width is $25955/10^{38}$. Both ends round to
0.58170036637956956596236307591342 at 32 decimal places. The method
reuses the earlier integer witnesses at every height through 28 and
extracts more information from them. The entropy is still unknown
exactly. See the [literature comparison](literature.md) for other
approaches claiming much higher precision. No record, priority or
external acceptance is claimed.

From the repository root, `python3 problems/honeycomb/paired.py`
checks the rational deductions using the stored [records](paired-ratios.txt).
`bash verify-paired.sh` regenerates those records and runs the tests.
The full replay requires Bash, GCC with C++20, unsigned 128-bit integers
and OpenMP, and Python 3.10 or newer. Python uses the standard library.

A second endpoint implementation uses Node.js big integers. Run
`node problems/honeycomb/verification/check_paired.cjs` from the root.
It checks the same records and trial polynomials by direct summation
of the exponential series through degree 110, a bitmask ladder walk,
and integer coefficient shifts. It shares the underlying derivation
and does not regenerate the witnesses.

## 1. Why the same witness can give a much narrower interval

For even height $H=2r$ use the [column transfer](necklaces.md)
$S=Q^{-1}C$, with $Q$ a one-site cyclic rotation of the mask basis,
$C$ the symmetric vertical-pair product, and $S^2$ strictly positive.
The log pressure per column is $\log\rho$, where $\rho$ is the Perron
root of $S$. The matrix commutes with $Q^2$. The positive right Perron
vector $x$ therefore satisfies $Q^2x=x$ by uniqueness and normalization.
This gives the identity for a left Perron vector

$$
S^\top Qx=CQ^2x=Cx=\rho Qx.
$$

Take the existing positive witness $v$ with $Q^2v=v$ and largest entry
at the empty mask 0. The C++ calculation checks these properties. Let
$r_i=(Sv)_i/v_i$, and take $L\le r_i\le U$ from the original
[integer ratio bounds](necklaces.md). In particular $L\le\rho\le U$.
Set $e=(U-L)/L$, $k=2^{H+1}e$. When $k<1$ we claim

$$
A=\frac{(Qv)^\top Sv}{(Qv)^\top v}
 =\frac{v^\top C v}{(Qv)^\top v},
\qquad
|\rho-A|\le (U-L)\frac{k}{1-k}. \tag{1}
$$

The second expression for $A$ uses $Q^2v=v$. The estimate does not
assume that $S$ is symmetric or that the bilinear form defined by $Q$
is positive definite.

**Proof.** Define $P_{ij}=S_{ij}v_j/(Sv)_i$. This is row stochastic.
Every row has its largest coefficient in column 0 before weighting,
since allowing no incoming dimers permits every vertical arrangement
available with any other incoming mask. With $v_0=\max_i v_i$ we have
$P_{i0}\ge2^{-H}$. Removing this common mass shows that $P$ contracts
the range of a real vector by at least the fraction $2^{-H}$.

Scale $x$ so $y_i=x_i/v_i$ has minimum one, and put $M=\max_i y_i$.
Since $y_i=(r_i/\rho)(Py)_i$, we have $|y_i-(Py)_i|\le eM$. Hence

$$
M-1\le(1-2^{-H})(M-1)+2eM,\qquad M-1\le k/(1-k).
$$

With $w_i=(Qv)_i v_i$, the quantity $A$ is the $w$-weighted mean
of $r_i$. The exact eigenvalue is the mean with weights
$w_i z_i$ where $z_i=(Qx)_i/(Qv)_i\in[1,M]$, by the left eigenvector
identity. Thus

$$
\rho-A=\frac{\sum_i w_i(z_i-1)(r_i-A)}{\sum_i w_i z_i}.
$$

Using $|r_i-A|\le U-L$ proves (1). For the stored height-28 witness
the original relative width is about $1.28\cdot10^{-27}$. After (1)
it is about $1.76\cdot10^{-45}$. This quadratic reduction in the
residual is what makes the extra trace useful.

## 2. Computing the two scalar products exactly

The first ten fields of each record are the unchanged
[rotation quotient](verification/necklaces.cpp) output. The optional
`PAIRED_PRESSURE` code in [paired.hpp](verification/paired.hpp) appends
three products. The original audit runs first.

Write $v=v_{\rm low}+2^{57}v_{\rm high}$ by splitting its 114-bit
entries. The three scalars are $(Qv)^\top v$, $(Qv)^\top S v_{\rm low}$
and $(Qv)^\top S v_{\rm high}$. Recombine the last two by linearity.
Apply the three passes of the usual column transform with **no
intermediate shifts**. Each pass sums at most $2^r$ entries, so all
transformed values are below $2^{57+3r}\le2^{99}$. The original
witness remains intact. The two work tables reuse previous allocations.

To turn a sum over the stored table into a sum over all masks, multiply
each fixed-word row by the number of distinct rotations of that word.
All varying words are present. Rotation permutes their order, leaving
the sum unchanged. Reading $v$ at the forward rotation of a mask
evaluates $Qv$ because $Q^2v=v$.

Each scalar is encoded by eight most-significant-first base-$2^{32}$
digits before propagating carries. The existing exact multiplication
routine supplies eight digits for each product of unsigned 128-bit
values. The sum of multiplicities is $2^H$ over all positions, so
each accumulated digit is below $2^{32+H}\le2^{60}$. Decode in Python
integers before dividing. At height 28 the four largest simultaneous
arrays are still the 1182 MiB used by the old audit. The
[small tests](verification/test_paired.py) independently reconstruct
each scalar through height 14 using full masks and subset sums.

## 3. Fourteen moments from the ladder and the cylinders

Fix horizontal period $N=128$. Use the [row Gram matrix](filtered/README.md)
$B_N$ and scale its eigenvalues by $\exp(-2Nc)$ with $c=5817/10000$.
Write $x_1\ge x_2\ge\cdots\ge0$ for the scaled eigenvalues, and
$s_j=\sum_i x_i^j$.

For $2\le j\le14$, $s_j=T(2j,N)e^{-2jNc}$. For $j=1$ the row trace
also has a direct interpretation. Incoming and outgoing vertical masks
join the two rows at disjoint column parities, giving exactly one
rung per column. The graph is the two-row periodic ladder. In the
column direction every column has the same transfer matrix

$$
D=\begin{pmatrix}
2&1&1&1\\1&0&1&0\\1&1&0&0\\1&0&0&0
\end{pmatrix}.
$$

Thus $s_1=\operatorname{tr}(D^N)e^{-2Nc}$. This first trace allows
a degree-six square in the lower test as well as the upper one.

The [path-tree comparison](necklaces.md) gives $E=4/(N2^N)$ for
changing the horizontal circumference from $N$ to any longer even
one, uniformly in the height. Indeed the only new identification
requires at least $N$ horizontal steps. The rooted simple-path trees
agree through depth $N-1$, so their squared-root probability measures
agree on polynomials through degree $N-1$. The log series there has
tail at most $2/(N2^N)$ in each measure. Taking the longer width to
infinity and also letting the height grow for the row Perron root gives

$$
|\log T(2j,N)-N\log\rho_{2j}|\le 2jNE,\qquad
|h-c-\log(x_1)/(2N)|\le E.
$$

The first bound applies for $2\le j\le14$. The ladder was counted separately.
For the second estimate one can compare successively taller tori at
width $N$ with squares of the same heights, using the free limit and
the row Gram spectral formula. This comparison retains exact
periodicity in the vertical direction.

With $[l_j,u_j]$ from (1), set $\delta_j=4jNE$. As $\delta_j<1$,
$e^{\pm\delta_j/2}$ lies between $1-\delta_j$ and $1+\delta_j$.
The records therefore give the enclosures

$$
(1-\delta_j)(l_j/e^{2jc})^N
\ \le s_j\le\
(1+\delta_j)(u_j/e^{2jc})^N.
$$

## 4. The gap test and the entropy endpoints

All trials below are fixed integers or rationals in [paired.py](paired.py).
The trace of every polynomial used has degree at most 14 and no
constant term. Bound it by expanding into signed multiples of the
enclosed $s_j$ and taking the appropriate interval endpoints.

Put $a=s_{14}^-/s_{13}^+\le x_1$. The replay verifies $a>1$ and
$s_{14}^+-a^{14}<(1/25)^{14}$. Thus every other $x_i$ lies below
$1/25$. For a sharper cutoff use $b=0.0185$, $g=$ `G` and
$q=$ `GAP`. The polynomial

$$
P(x)=x^2(g-x)^2 q(x)^2
$$

is nonnegative everywhere. Check $2/25<g$ and positivity of every
coefficient of $q(b+t)$. Consequently $x(g-x)$ and $q(x)$ are
positive and increasing on $[b,1/25]$. The upper trace bound for
$P$ lies strictly below $P(b)$, ruling out even one eigenvalue in
that interval. The near cancellation of $g-x_1$ helps numerically.
No estimate of $g-x_1$ is assumed.

Let $u$ and $v$ now denote the trials `LOW` and `HIGH`. Set

$$
F(x)=x(x-b)u(x)^2,\qquad J(x)=x^2v(x)^2.
$$

Both increase strictly on $[1,\infty)$ by the positive shifted
coefficient checks at 1. All complementary eigenvalues contribute
nonpositively to $F$ and nonnegatively to $J$. For the displayed
candidate endpoints $h_-,h_+$ the replay verifies

$$
F(e^{2N(h_-+E-c)})<\sum_i F(x_i)\le F(x_1),\qquad
J(x_1)\le\sum_i J(x_i)<J(e^{2N(h_+-E-c)}).
$$

The two arguments on the outside are greater than one. Monotonicity
and the bound on $|h-c-\log(x_1)/(2N)|$ yield the claimed interval.

All powers and products are exact after directed rounding. To enclose
$e^z$ for $0\le z\le32$, sum through degree 54 at $y=z/32$ and
bound the tail above by the final term times $y/(55-y)$. Round
outward to the $10^{-56}$ grid before the 32nd power and again after
it. Column radii and scaled traces are rounded outward on that grid.
Tests moving either endpoint inward by $10^{-38}$ fail these particular
inequalities. This is a statement about the tests' resolution.

## 5. Trial selection and scope

The coefficient search was separate. Using approximate midpoints
of scaled power sums and a tentative leading value, form the matrix
of a quadratic trace form on polynomial coefficients. Solve against
the vector of monomials at the desired trial point, scale the leading
coefficient to $10^{30}$ and round. Use the leading point for the
two endpoint tests and $b$ for the gap test. The preliminary estimate
for $g$ came from a value inside the previous local interval. Precision
of these choices is immaterial to the verification.

The [directional upper bound](tilt.md) improves $1/16$ to
$17-12\sqrt2$ on eigenvalue ratios. This is useful for pressure
comparisons but remains too coarse to recover this precision by itself. The trace-specific support test
and the two-sided Perron estimate are the additional steps here.
The argument is independent of the proposed spatial Poisson law.
