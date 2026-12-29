# Two-sided local covariance estimates

**Candidate proof · 29 December 2026.** This argument uses the row bounds of [the slab argument](slab-load.md), the sign expansion of [the run reversal argument](row-anticoncentration.md), the through-vertex inequality of [the path comparison](path-cap.md) and the [Gaussian row tail](row-tail.md) for even columns at odd heights. Constants are absolute and may change from line to line. Put $h_n(x)=\min(x^2/n,|x|)$ for $n\ge1$. For any two sites $a,b$ at vertical separation $n$ and horizontal displacement $x$, the candidate conclusion is
$$
 c\,\frac{\tau^n}{\sqrt n}\exp[-C h_n(x)]
 \le C_{ab}\le
 C\,\frac{\tau^n}{\sqrt n}\exp[-c h_n(x)] . \tag{1}
$$
Here $C_{ab}$ denotes absolute plane covariance. The constants in the two exponents need not agree. This is a bound of the form of a heat kernel with exponential tails beyond linear displacement. It gives neither a limiting density nor a diffusion coefficient.

## Upper bound

First the assumed whole-tail estimate extends to either start parity, either direction and every target row. In symbols,
$$
 \sum_{\substack{b\text{ on target row}\\|b_x-a_x|\ge r}} C_{ab}
 \le C\tau^n \exp[-c h_n(r)],\qquad r\ge0. \tag{2}
$$
Indeed reflect by $(x,y)\mapsto(x+1,-y)$ if necessary, then translate the start to row zero and column 0 or 1. By the neighboring-site comparison in [the slab argument](slab-load.md) we may move the start to column zero and each target to an even column at cost at most $32^2$. When $n$ is even, move the resulting target one step upward to row $n+1$, at cost at most 32. The move is legal since the column is even. The horizontal displacement changed by at most two, and each resulting column has at most two preimages if odd columns are always moved right. For $r\ge4$, $h_{n+1}(r-2)\ge h_n(r)/8$. Bounded $r$ are covered by the entire-row estimate.

For $n\ge2$ split at the intermediate row at distance $j=\lfloor n/2\rfloor$ from $a$. The through-vertex inequality gives
$$
 C_{ab}\le16\sum_{v\text{ on this row}} C_{av} C_{vb}.
$$
Each summand has either $|v_x-a_x|\ge |x|/2$ or $|v_x-b_x|\ge |x|/2$. Apply (2) to the large-displacement factor and use the uniform point-mass upper bound from [the run reversal argument](row-anticoncentration.md) on the other factor. Since $j,n-j$ are comparable to $n$, this proves the upper bound in (1). For $n=1$ just use (2).

## Lower bound

Orient the sites with $a$ below $b$. Give all simple paths from $a$ to row $n$ above it probability proportional to $w(P)$. Their normalization is comparable to $\tau^n$, by (1) of [the slab argument](slab-load.md) and the neighbor comparison in both directions. Let $X$ be the random horizontal displacement at the endpoint.

Here are details of what is needed from the positive expansion in [the run reversal argument](row-anticoncentration.md). All but an exponentially small mass is partitioned into sign classes with $m\ge c_0 n$ selected runs of the same length $1\le\ell\le K$. Given the activated intervals and the covered signs, every uncovered sign is independent with probabilities at least $p>0$ for either value. Except on probability $O(1/n)$ at least $m/2$ signs are uncovered. In the independent mixture representation reveal which uncovered signs use fair coins, and reveal the other signs. Except on a further probability $O(1/n)$ this gives at least $\delta n$ fair signs for a fixed $\delta>0$. Conditional on all revealed data, on these good outcomes we have
$$
 X=B+\ell\sum_{j=1}^{k}\xi_j,\qquad \delta n\le k\le n, \tag{3}
$$
where $B,k,\ell$ are known integers and the $\xi_j$ are independent fair signs. The exceptional outcomes are measurable before the fair signs are sampled.

A fixed positive fraction of the data in (3) also have $|B|\le A\sqrt n$ for a fixed finite $A$. Indeed use (2) and the lower bound on the normalization to make $\Pr(|X|>A\sqrt n/2)$ smaller than $1/8$ for large $A,n$. On good outcomes the conditional variance of $X-B$ is at most $K^2n$, so the probability there of $|X-B|>A\sqrt n/2$ is at most $4K^2/A^2$. The asserted additional restriction on the data is measurable before sampling the fair signs. In particular we do not condition the fair signs to give small $X$.

Fix $|x|\le\delta n/4$. On each of these restricted data sets choose an integer $s$ of the parity of $k$ nearest to $(x-B)/\ell$. For all sufficiently large $n$, $|s|\le k/2$ and $|B+\ell s-x|\le K$. The elementary binomial estimate
$$
 2^{-k}\binom{k}{(k+s)/2}\ge c k^{-1/2}\exp[-C s^2/k]
 \quad (|s|\le k/2,\ s\equiv k\!\!\!\pmod2)
$$
follows from the two-sided Stirling bounds, since the binary relative entropy from $1/2$ is bounded by a constant times $(s/k)^2$ on this interval. Therefore from (3)
$$
 \Pr(|X-x|\le K)\ge c n^{-1/2}\exp[-C x^2/n].
$$
The estimate is uniform before averaging over the good data. For an individual site the lattice spacing $2\ell$ could matter. The neighbor comparison removes this issue. Each of the at most $2K+1$ possible sites in the window has covariance at most $32^K$ times that at the specified target. Multiplying the last display by the path normalization gives the desired pointwise lower bound for $|x|\le\delta n/4$.

For $|x|>\delta n/4$, apply the neighbor comparison from the target at zero displacement along the target row. It costs at most $32^{|x|}$. Since $h_n(x)\ge(\delta/4)|x|$, this is absorbed by increasing the constant in the exponent of the lower bound. For the finitely many smaller heights one uses positivity at zero displacement and the same argument. This proves (1).

## Link to the winding density

For $\rho_H$ on the reference torus, the [slab lower bound](slab-load.md) and [single-cut upper bound](row-anticoncentration.md) give
$$
 \rho_H\asymp\Delta_H\asymp\tau^H/\sqrt H .
$$
By (1) this is also comparable to $C_{(0,0),(0,H-1)}$. These orders alone do not give the leading constant or a local limit theorem.

At a usable common cut of two loops only displacement zero is needed in the [pair estimate](pair-rate.md). For any crossing gap $k$, all four source-target entries are at most $C\tau^{H-1}/\sqrt{H-1}$ by (1). Thus the [square-root comparison](path-cap.md) bounds $M_H(k,k;0)$ by $C'\tau^{2H}/H$. There are at most $26H$ gaps. Replacing the trace in (4) of the pair argument by its actual zero-displacement part therefore gives
$$
 P_H\le C\tau^{2H},\qquad
 1\le J_H/\rho_H^2\le C' H.
$$
The exceptional pairs discarded there have exponentially smaller total weight. Summing over a moving range of gaps may still be necessary to determine the sharp order.
