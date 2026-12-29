# A Gaussian bound on the horizontal displacement

**Candidate proof · 29 December 2026.** In the infinite unit-activity honeycomb lattice write $M_u$ for the indicator of a vacancy and $C_{uv}=|\operatorname{Cov}(M_u,M_v)|$ for distinct sites. Use the [rate and reflection argument](bridges.md). For odd $n\ge1$ and $r\ge0$ we claim
$$
 \sum_{\substack{x\in2\mathbb Z\\|x|\ge r}} C_{(0,0),(x,n)}
 \le A\tau^n\exp\{-a\min(r^2/n,r)\} . \tag{1}
$$
Here and below the positive constants are uniform in $n,r$. The linear exponent at very large displacements is necessary in this type of bound. A specified path of length $O(n+|x|)$ alone has weight at least $16^{-O(n+|x|)}$.

The polynomial approximation is the [Carne–Varopoulos argument](literature.md) adapted to a reflection space. We have exponentially small short-time entries far from the origin. Treating blocks of columns removes a loss of order $\sqrt n$ when summing pointwise bounds.

## 1. Vertical translations act by a contraction

For $i\in\mathbb Z$ put $K_n(i)=C_{(0,0),(2i,n)}$ for odd $n$. Its sign before taking absolute values is positive because the vertices are of opposite colors. Write $g_n=\sum_i K_n(i)$. The [reflection ratios](bridges.md#a-numerical-lower-bound-by-reflection) give $g_n\le g_1\tau^{n-1}$. We also need
$$
 \sum_{|i|\ge l} K_n(i)\le q^{2l},\qquad q=3/4,\quad l\ge0\text{ integral}. \tag{2}
$$
Every contributing simple path has at least $2l$ steps. In the successive deletion walk one stops at the current vertex $v$ with probability $R_v$ and steps to each neighbor $u$ with probability $R_v R_u(G-v)$, where $R$ denotes the vacancy ratio in the indicated current graph. Each stopped path has probability equal to its squared deletion weight divided by the initial vacancy ratio. The chance of surviving each step is at most $q$. This proves (2) by the [single-path identity](bridges.md#identification-with-the-correlation-rate).

On formal real vectors indexed by columns and nonnegative depths set
$$
 \langle e_{i,k},e_{j,l}\rangle
    =\tau^{-2k-2l} K_{2k+2l+1}(j-i).
$$
This form is positive semidefinite. Take the vacancies at $(2i,-2k)$, multiply by $\tau^{-2k}$ and center them. The inner product is covariance with the second vacancy reflected about $y=1/2$. In symmetric free boxes, conditioning on the occupied crossing edges leaves two independent, reflected halves. The form is therefore a covariance of conditional expectations. Pass to the plane on each fixed finite set by locality. The change of scale was chosen so that a translation by two rows has operator norm at most one.

Indeed the shift $T e_{i,k}=e_{i,k+1}$ is symmetric on finite combinations. For each such $f$, $\|T^m f\|$ is bounded uniformly in $m$, by the bound on $g_n$ applied to each entry. By Cauchy–Schwarz,
$$
 \|Tf\|^2=\langle f,T^2 f\rangle\le\|f\|\|T^2f\|.
$$
Thus the shift preserves null vectors. Iterating with shifts by $2,4,\ldots$ gives
$\|Tf\|\le\|f\|^{1-2^{-j}}\|T^{2^j} f\|^{2^{-j}}$ for nonzero norm. Let $j$ grow. On the quotient and completion, $T$ is a bounded self-adjoint contraction. In particular, writing $n=2m+1$,
$$
 \langle e_{i,0},T^m e_{j,0}\rangle=\tau^{-2m}K_n(j-i).
 \tag{3}
$$

## 2. Estimates for separated blocks

For an integer $L\ge1$ use $I=\{0,\ldots,L-1\}$, $J=\{2L,\ldots,5L-1\}$. Let $f,g$ be the respective sums of depth-zero vectors, both divided by $\sqrt L$. The row bound at height one gives $\|f\|^2\le g_1$ and $\|g\|^2\le3g_1$. By (2)–(3),
$$
 0\le \tau^{-2m}\sum_{2L\le i\le4L}K_{2m+1}(i)
 \le\langle f,T^m g\rangle,\qquad
 0\le\langle f,T^k g\rangle\le\tau^{-2k} q^{2L}.
 \tag{4}
$$
Every index in the displayed range occurs for **all** $L$ origins in $I$. In the second estimate every index arising in the two blocks is at least $L$ and occurs at most $L$ times. The nonnegative covariance entries are essential here.

For the Chebyshev polynomials $P_j(\cos\theta)=\cos(j\theta)$ and the sum $S_m$ of $m$ fair signs,
$$
 T^m=\mathbb E\,P_{|S_m|}(T).
$$
This is the polynomial identity from taking the real part of the characteristic function, applied to $T$. Each polynomial has operator norm at most one on $T$ by self-adjointness. Its coefficient absolute sum is at most $3^j$ by $P_{j+1}=2tP_j-P_{j-1}$. For $j\le L/32$ the second estimate in (4) gives
$$
 |\langle f,P_j(T)g\rangle|
 \le (3/\tau^2)^j q^{2L}
 \le \left(300^{1/32}q^2\right)^L .
$$
Here $\tau>1/10$ and $300 q^{64}<1$. For larger $j$ use $\|f\|\|g\|\le\sqrt3\,g_1$. The chance of $|S_m|>L/32$ is at most $2\exp(-L^2/(2048m))$ for $m>0$, by the exponential moment bound $\cosh t\le e^{t^2/2}$. It is zero for $m=0$. Substitution in (4) proves
$$
 \sum_{2L\le i\le4L}K_n(i)
   \le A\tau^n\exp\{-a\min(L^2/n,L)\}. \tag{5}
$$

## 3. Sum the tail

For $r\ge8$ and $r\ge\sqrt n$ start at $L=\lfloor r/4\rfloor$ and use (5) at $L,2L,4L,\ldots$. These intervals cover all $i\ge r/2$. Since $L\ge r/8$, the initial exponent before the constant $a$ is at least $\min(r^2/n,r)/64$, hence at least $1/64$. It at least doubles each time. The sum is bounded by a constant times the first exponential. Left-right symmetry gives the other tail. For $r<8$ or $r<\sqrt n$ the bound on $g_n$ suffices. This proves (1).

The [local comparison](row-local.md) extends the bound to the other parities. The [slab argument](slab-load.md) uses only (1) to obtain the lower bound on the density of winding loops. No normal limiting distribution is assumed.
