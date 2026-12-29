# Harmonic fluctuations persist up to sublinear times

**Candidate extension to the [harmonic comparison](harmonic.md).** Use its notation and hypotheses. Assume uniformly bounded variation and supremum norms for the sampled tests and temperature profiles. Let $Y(s)=\sqrt N(A_\phi(s)-\mathbb EA_\phi(s))$ for either preparation, always centering by the expectation at the observation time. Then
$$
\left\|\sup_{0\le s\le t}|Y(s)-Y(0)|\right\|_{L^4}
\le C\sqrt{t/N}. \tag{1}
$$

In particular every $t_N=o(N)$ preserves the initial centered limit law uniformly on $[0,t_N]$. This is a different question from comparing mean profiles. The harmonic expectations agree to within $O(1/N)$ at **every** time, so either preparation's time-dependent mean may serve as a common centering at fluctuation scale. Holding the initial centering fixed is a separate issue if the mean evolves.

## An increment calculation

Write $W=\widehat W_\phi$ for the exact energy-test matrix and $S=S_h$ for the semigroup at lag $h$. By (3) and the commutator estimate in the harmonic note,
$$
\|A^\top W+WA\|_1\le 2V(\phi)+8\|\phi\|_\infty+2\|A\|M(\phi)\le C.
$$
Consequently $B_h=S^\top W S-W$ has trace norm at most $Ch$ by integration, and operator norm at most $2\|W\|$. Its squared Frobenius norm is at most $Ch$ as well.

At an arbitrary deterministic starting time $s$, $Z(s+h)=S Z(s)+\xi$, with $\xi$ a centered Gaussian independent of $Z(s)$ and having covariance $P_h=\int_0^h S_v GG^\top S_v^\top\,dv$. We have $\|P_h\|\le2$ and $\operatorname{Tr}(P_h)\le h\operatorname{Tr}(GG^\top)\le16h$. Since the covariance of $Z(s)$ has norm at most four, each of the three terms in
$$
2N[A_\phi(s+h)-A_\phi(s)]
=Z(s)^\top B_h Z(s)+2Z(s)^\top S^\top W\xi+\xi^\top W\xi
$$
has variance at most $Ch$. The first uses $\|B_h\|_F^2\le Ch$. The second uses independence and $\operatorname{Tr}P_h\le16h$. The last uses $\|P_h\|\operatorname{Tr}P_h\le32h$. Thus $\mathbb E|Y(s+h)-Y(s)|^2\le Ch/N$.

The centered increment is a centered quadratic form of a Gaussian vector. For any such form $X=\sum_j c_j(\xi_j^2-1)$ in independent standard normals, $\mathbb E X^4\le15(\mathbb E X^2)^2$ by direct expansion using second and fourth moments 2 and 60. It follows that
$$
\mathbb E|Y(s+h)-Y(s)|^4\le C(h/N)^2.
$$
At level $m\ge0$ on a dyadic grid of $[0,t]$, the fourth power of the largest adjacent increment is bounded by the sum of fourth powers of all $2^m$ increments. Its $L^4$ norm before taking the fourth power is therefore at most $C\sqrt{t/N}\,2^{-m/4}$. Every dyadic point can be reached from zero using at most one such increment per level. Summing the geometric series by the triangle inequality and using path continuity gives (1).

## The two fluctuation laws

Suppose $N^{-1}\sum_i \phi_i^2 T_i^2\to v$. For the kinetic preparation the initial covariance is $\operatorname{diag}(0,2D)$, so $N\operatorname{Var}A_\phi(0)\to 2v$. For Gibbs the covariance differs from $\operatorname{diag}(D,D)$ by a uniformly trace-bounded error and the test matrix differs from $\operatorname{diag}(D_\phi,D_\phi)$ by another such error. The Gaussian trace formula
$$
N\operatorname{Var} A_\phi(0)=\frac{1}{2N}\operatorname{Tr}(W C W C)
$$
and uniform operator norm bounds show the limit is $v$. In both cases diagonalization yields $Y(0)$ as a sum of at most $2N$ independent multiples of centered squared standard normals, with coefficients bounded by $C/\sqrt N$. For positive limiting variance the sum of fourth moments vanishes, giving the Gaussian limit by Lyapunov's theorem. For zero limiting variance the limit is zero in probability. Linear combinations give joint limits for any fixed collection of tests with the corresponding cross integrals.

The profiles are indistinguishable by unscaled Lipschitz energy observables, even on diffusive intervals. Their centered energy fluctuations retain a factor of two in variance throughout every sublinear interval. Neither argument settles what happens to those fluctuation laws at ballistic or diffusive times.
