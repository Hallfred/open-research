# Range control and a square-root upper bound for the pair discrepancy

Candidate proof, 29 December 2026. Use the fixed torus of height $H$ and width $N=256H$ in the [pair criterion](pair-criterion.md). A short label has at most $12H$ vertices, with odd vertical winding. Write $W(C)$ for the horizontal span of its compact lift, i.e. maximum minus minimum. Let $p_{H,d},\rho_H,g_d=p_{H,d}/\rho_H^2,J_H$ be as in that criterion.

The only new analytic inputs needed below are the square-root cap for two disjoint plane paths in [the path comparison](path-cap.md), the local upper bound
$$
 C_{ab}\le C\tau^n n^{-1/2} e^{-c h_n(x)},\qquad
 h_n(x)=\min(x^2/n,|x|)
 \tag{1}
$$
for sites $n\ge1$ rows and $x$ columns apart, and $\rho_H\ge c\tau^H/\sqrt H$. The last two follow from the [local estimates](row-local.md), [slab comparison](slab-load.md) and [Gaussian row tail](row-tail.md). We also use the ordinary vacancy comparison, the unit cubic cycle bound with $B=0.3172$ and $\tau>0.1108$. Constants below may change from line to line. We propose
$$
 \sum_{d=1}^{40H}|g_d-1|\le C\sqrt H,\qquad
 1\le J_H/\rho_H^2\le C\sqrt H . \tag{2}
$$
This would give sufficiency of $N_{\rm target}\sqrt H\,\Delta_H^2\to0$ in the pair criterion. The remaining gap to its necessary condition is polynomial.

## 1. An open-path bound for up to two paths

Write $w_G(S)=[Z(G-S)/Z(G)]^2$. For $m=1,2$ and a union of $m$ disjoint simple plane paths with $L$ vertices,
$$
 w_\infty(S)\le C B^L . \tag{3}
$$
It suffices to prove this on large regular tori and pass to the plane. Drop paths shorter than 28 vertices, which increases the weight and costs at most $B^{-54}$ in the claimed constant. Choose one unused incident edge at each endpoint of each retained path, and remove the union of those edges, of size $e\le4$. Every removed edge touches a retained endpoint.

Make two groups of three copies of this modified graph, reversing the bipartition in the second group. For each original vertex $v$ with degree deficit $d_v$, link its copy in the first group at index $i$ to its copies in the second group at indices $i+j$ modulo three, for $0\le j<d_v$. This is simple, cubic and bipartite. Every endpoint receives the link with $j=0$. Thus each path closes with its twin to an even cycle of length at least 56, and the new selected set $S'$ is six copies of $S$. The modified graph has matching count at most $2^{6e}Z(G)^6$, since $\sum d_v=2e$ and we added $6e$ edges. After deleting $S'$ the count is at least $Z(G-S)^6$. Apply the cubic union-of-cycles estimate of the [winding note](winding.md) to get $2^{-12e}w_G(S)^6\le B^{6L}$, proving (3).

In the completion above, $S$ and $L$ refer to the retained paths after the initial short-path removal. Restoring the dropped paths costs only the constant already allowed.

If starting sites are fixed, (3) implies total weight for $L\ge t$ at most $C e^{-c t}$ by summing at most $C(L+1)2^L$ simple path choices. It also gives an estimate for the total number $V$ of vertical steps. Each intervening horizontal run contributes, together with its preceding vertical step, a factor at most
$$
 a=\sum_{j\ge1}2B^{j+1}=2B^2/(1-B)<0.295.
$$
There is only one possible vertical direction at a given site. The two end runs have geometrically summable weights, including zero length. A path with no vertical steps has a finite total bound as well. Thus the sum for $V\ge t$ is at most $C(t+1)(0.295)^t$, allowing both paths and rounding $t$ to an integer. These estimates also hold for fixed ending sites by reversal. We use
$$
 \beta=(0.295)^{11/6}<0.1108<\tau,\qquad
 (2B)^{16}<\tau^2. \tag{4}
$$

## 2. Cuts with controlled load

For $m=1,2$ consider a single short loop or a pair of short loops with starts at positive separation at most $40H$. We always lift the prescribed minima to the same range of columns. Each span is at most $6H$. For every row boundary $i$ interpret the rows above it cyclically as $1,\ldots,H$ and form the load
$$
 D_i=\sum_{(x,y)\in S} (q^{y-1}+q^{H-y}),\qquad q=3/4
$$
in those coordinates. Call the cut usable if each path crosses exactly once and $D_i\le K=1536$. A cut where all paths cross exactly once is called common, regardless of load. Only the upward direction occurs there when each loop is positively oriented.

If the total vertical count exceeds $11mH/6$, all such label probabilities together are bounded by $O(H^C\beta^{mH})$ by the cyclic run count, since the starting vertical edges have only polynomially many choices on the reference torus. This includes all mark choices and all offsets under consideration. Otherwise the number $u$ of common cuts satisfies $(m+2)H-2u\le V\le11mH/6$, so $u\ge H/6$. Indeed a noncommon cut has at least $m+2$ steps by odd winding. The sum of loads over all cuts is at most $8L\le192H$. At most $H/8$ cuts have high load, leaving at least $H/24$ usable cuts.

Cut at one usable boundary and translate its first crossing to column zero, with bottom row 1 and top row $H$. The translation preserves the vertical-edge convention. For $m=2$ the crossings are ordered left to right and have even gap $k\in[2,46H]$. The leftmost loop in this order has the leftmost minimum. Indeed it separates the ends of the cylinder and the other loop lies to its right. The ordering agrees at every common cut by intersecting with a horizontal line at half-integral height. Equivalently the cut paths are disjoint bottom-to-top arcs in a strip. The start and end column tuples agree and are $z=(0)$ or $z=(0,k)$.

Consider the plane measure $\mathcal M_z$ on ordered disjoint simple paths from $(z_i,1)$ to $(z_i,H)$ in this slab with weight $w_\infty(S)$. Here and below a tuple subscript indexes the paths. We keep $D_0\le K$ but may drop the length restrictions. Set $M=m/2$. The needed estimate is
$$
 \mathcal M_z\{X\ge u\}\le C\tau^{mH} H^{-M} e^{-c u/\sqrt H},
 \quad X=\max_{i,(x,y)\in P_i}|x-z_i|,\quad u\ge0 .
 \tag{5}
$$
Even after dropping the length restrictions, adding the vertical edges across the artificial seam forms disjoint simple loops on the cylinder with no horizontal identifications. Their order at common cuts is therefore still fixed. In this measure the interior cut definitions use the same cyclic loads, and $0,H$ are declared usable with the specified crossing columns. A path of length at most $12H$ from the original torus has authentic lifted neighborhoods for the slab comparison, even for the largest gap, since the width is $256H$. Its torus squared weight is at most $4^{2K}$ times the plane weight by sequential vacancy locality.

To see the accounting, sum any translation-invariant family of mark events over all $N$ first columns, and count at least $H/24$ usable cuts per nonexceptional tuple. Each boundary has at most $N$ origin choices, and the lifted paths and origin recover the tuple. The factor $2^m$ for the alternating colors is fixed. Thus a density per first column is bounded by a constant times the sum of the relevant masses in (5) over the possible $z$, plus the error in (4) for exceptional cycles. The same reasoning holds when the event implies a range bound for **every** choice of usable cut.

## 3. Slab kernels and atypical intervals

For rows between usable cuts $i<j$ put $r=j-i$, and write $s,t$ for the two ordered crossing column tuples. The path pieces lie entirely in these $r$ rows. Let $K_r(s,t)$ denote their total unrestricted plane weight, requiring disjointness, correct endpoints and confinement only. Dependence on the starting row is suppressed. For $r=0$ take the identity kernel. For $r\ge1$, with the sup norm on tuples,
$$
 K_r(s,t)\le C\,\tau^{mr}(1+r)^{-M}\exp[-c h_r(\|s-t\|_\infty)]. \tag{6}
$$
For $m=1$ this is (1) at row distance $r-1$. For $m=2$ use the disjoint-path cap and $(\sqrt A+\sqrt B)^2\le2(A+B)$ to bound by the two products of covariances. Both start sites are odd and both terminal sites even, as required. In either pairing the largest horizontal displacement is at least the ordered sup norm, by monotonicity of the ordered matching on the line. For $r=1$ the endpoints have opposite parity and the same-row covariances are at most $q^{|x|}$ by the stopped-path survival bound. This proves (6) in all cases.

After division by $\tau^{mr}$ the kernel has bounded row and column sums, and supremum at most $C(1+r)^{-M}$. The same statements hold with the exponent in (6) halved by summing the Gaussian and exponential tails in $m$ horizontal coordinates. In particular restricting to $\|s-t\|_\infty\ge u$ gains the factor $e^{-c' h_r(u)}$ in all three bounds.

We also need pieces between **consecutive** usable cuts. The absence of a usable cut inside may depend on the exterior. The following two alternatives remove that dependence. Write $L,V$ for the number of sites and vertical steps strictly within the piece, excluding both join edges. If $V\le11mr/6$, there are at least $r/6-2$ common interior boundaries, since $(m+2)(r-1)-2u\le V$ for their number $u$. Each must have load above $K$. Across all interior cuts, sites of the piece contribute at most $8L$. At a cut $i+a$ with $1\le a<r$, exterior sites contribute at most
$$
 q^a D_i+q^{r-a} D_j .
$$
Indeed, measured from that cut in one direction the path of rows to an exterior site goes through the left boundary, and in the other it goes through the right boundary. Summing gives at most $6K$. Therefore $8L+6K\ge K(r/6-2)$, so $L\ge32r-1536\ge16r$ for $r\ge96$.

Define an enlarged bad-interval kernel by retaining all pieces when $r<96$, and otherwise requiring either $V>11mr/6$ or $L\ge16r$. Its row and column sums are at most $C\tau^{mr}e^{-c r}$ by (3)–(4), including any polynomial factors in a reduction of $c$. If the piece contains a point with horizontal displacement at least $u$ from its own starting column, then $L\ge u$ as well. The absolute length estimate also bounds both sums by $C e^{-c_0 u}$. Interpolating the two bounds gives, after normalization by $\tau^{mr}$,
$$
 \text{row and column sums}\le C e^{-c(r+u)},\qquad
 \text{supremum}\le C(1+r)^{-M}e^{-c(r+u)}. \tag{7}
$$
For detail, raise the first bound to $1-\epsilon$ and the second to $\epsilon$, choosing $\epsilon>0$ with $\epsilon m|\log\tau|<(1-\epsilon)c$. A further reduction of the decay constant pays for the polynomial in the supremum. The displacement condition on vertices implies the length condition even for a column sum with fixed terminal tuple.

## 4. Increment control without assuming a Markov law

Scale $\mathcal M_z$ by $H^M/\tau^{mH}$ and denote the resulting finite measure by $\mu$. Its mass is uniformly bounded by (6). At a usable cut $i$ denote the ordered tuple of crossing positions by $Z_i$, with $Z_0=Z_H=z$.

For fixed cuts $0\le i<j\le H$, on the event both are usable split the paths into the three slabs of sizes $i,j-i,H-j$. The full plane weight is at most a constant times the product of their separate plane weights. Indeed delete slab by slab. For a site the log vacancy changes by at most $(\log4)q^d$ where $d$ is its distance in rows to the nearer slab boundary row. Each slab's sum of discounts is at most the sum of the loads at its two boundary cuts. The total for these three slabs is bounded by $6K$, with no dependence on the cut positions. Empty slabs incur no load. Endpoint parity and order are inherited. Forgetting remaining constraints now enlarges a positive sum of products of (6), with the exterior endpoints fixed to $z$. The cutting is injective because the joining edges are determined by the two tuples.

In the normalized product take the supremum for a longest slab, of size at least $H/3$, and sum the other kernels using their row or column bounds in the directions of the two fixed endpoints. This cancels the factor $H^M$. It proves
$$
 \mu\{i,j\text{ usable},\ \|Z_j-Z_i\|_\infty\ge u\}
     \le C e^{-c h_{j-i}(u)}. \tag{8}
$$
For consecutive usable cuts the same argument with (7) bounds the mass by $Ce^{-c(j-i+u)}$ when the intervening piece has range at least $u$ from its starting tuple. In particular this is $Ce^{-c(j-i)}$ without any range restriction.

For an integer $t\in[0,H]$ let $I(t)$ be the last usable cut at or before $t$ and set $Y_t=Z_{I(t)}$. The mass with $t-I(t)\ge a$ is at most $Ce^{-ca}$ by summing consecutive-gap bounds over $i\le t-a$ and $j>t$, for $a>0$. At $a=0$ use bounded total mass. For $0\le s<t\le H$, $d=t-s$ and $u>0$ we claim
$$
 \mu\{\|Y_t-Y_s\|_\infty\ge u\}\le C e^{-c h_d(u)} .\tag{9}
$$
Fix delays $a=s-I(s)$ and $b=t-I(t)$. If the proxy cuts coincide the event is empty. Otherwise their separation is at most $d+a$. Take the cube root of the product of both delay bounds and (8), obtaining
$$
 C\exp[-c'(a+b+h_{d+a}(u))].
$$
Since $a+h_{d+a}(u)\ge h_d(u)/2$, half the exponent can be retained for summing over $a,b$. For this elementary inequality, use $d+a\le2d$ when $a\le d$. Otherwise either $a\ge u$ or $d+a<2u$. This proves (9).

## 5. From increments to the range

For $A\ge1$ use grids $\lfloor Hj/2^\ell\rfloor$ for $0\le j\le2^\ell$ and $0\le\ell\le\lceil\log_2 H\rceil$. Every new point is at distance at most $3H2^{-\ell}$ from its left parent on the preceding grid. Duplicate points can be ignored. Compare each increment to $A\sqrt H\,2^{-\ell/4}$. The exponent in (9) is at least $c A2^{\ell/4}$ since $2^\ell\le2H$. Both level-zero positions are $z$. The final grid contains every integer time. Along the ancestors thresholds sum to $C A\sqrt H$, while the union bound is
$$
 C\sum_{\ell\ge1}2^\ell e^{-c A2^{\ell/4}}\le C' e^{-c' A}.
$$
This controls every usable position. For vertices within an intervening gap the additional displacement exceeds $A\sqrt H$ on mass at most
$$
 C\sum_{0\le i<j\le H} e^{-c(j-i+A\sqrt H)}
 \le C H e^{-cA\sqrt H}\le C'e^{-c'A}
$$
by (7) and the three-slab comparison. Together these prove (5), extending to smaller thresholds by the bounded mass of $\mu$.

### A local modulus, uniform in the starting gap

For $1\le r\le H$ an integer and $w\ge\sqrt r$, consider the event that two vertices of the same path at row distance at most $r$ have horizontal separation at least $w$. Its mass in the scaled measure $\mu$ is at most
$$
 C(H/r)e^{-c w/\sqrt r}+C H e^{-c w}. \tag{9a}
$$
For a site in row $y$ use the proxy $Y_{y-1}$, so that the site belongs to the gap starting at its proxy. The bound within all gaps at once, with threshold $w/4$, is the second term by (7). Cover integer times by windows of length $2r$ starting at multiples of $r$, truncating at $H$. Every pair at distance at most $r$ lies in one such window. In each window apply the same dyadic argument using (9), relative to its leftmost time. Include the level-zero increment between the two ends using (9) directly. The mass for oscillation above $w/2$ is at most $C\exp(-c w/\sqrt r)$ per window, enlarging the constant for bounded $w/\sqrt r$. This proves (9a). Cyclic row distances are allowed too by passing through the two equal seam values and halving the threshold for an end window.

In particular for $w=\varepsilon\sqrt H$ and $r=\lfloor\varepsilon^{5/2}H\rfloor$, the limit superior at fixed $0<\varepsilon<1$ is at most $C\varepsilon^{-5/2}\exp(-c\varepsilon^{-1/4})$, smaller than every fixed power of $\varepsilon$ as $\varepsilon\downarrow0$.

### Local density of usable cuts

For $1\le r\le H$,
$$
 \mu\{\exists\,0\le a\le H-r:\ \#\{i\text{ usable}:a<i<a+r\}\le r/48\}
 \le CH^2 e^{-cr}.\tag{9b}
$$
Indeed extend the interval endpoints outward to the nearest usable cuts $i,j$. There are at most $r/48+2\le (j-i)/48+2$ usable cuts strictly between $i$ and $j$. In the proof of (7), for $s=j-i$ we now have either $V>11ms/6$ or at least $(7/48)s-4$ heavy interior boundaries, giving $L\ge28s-1920\ge16s$ when $s\ge160$. Thus (7) and the three-slab estimate still hold, with changed constants. Sum over at most $(H+1)^2$ possible extended pairs. For windows crossing the seam it suffices to retain the longer of their two ordinary pieces and reduce the required density by a factor of two.

### One-sided version for plane paths

For a simple path between rows 0 and $n$, with no confinement, take candidate cuts $0,\ldots,n-1$ and loads $D_i=\sum_{(x,y)\in P}q^{\min(|y-i|,|y-i-1|)}$. A usable cut is a singleton with $D_i\le K$. If none is usable the path has either $V>11n/6$ or at least $7n/12$ heavy singletons, so $8L\ge K(7n/12)$ in the latter case. Its total mass for a fixed start is thus $O(\tau^n e^{-cn})$.

Otherwise let $i$ be the first usable cut. The prefix ending just below it lies in rows $\le i$, and everything else lies in rows $\ge i+1$. Denote its own vertex and vertical-edge counts by $L,V$, excluding the joining edge. If $V\le11i/6$, then $3i-2u\le V$ implies at least $u\ge7i/12$ singleton cuts among $0,\ldots,i-1$, all heavy. Each exterior vertex contributes there a factor $q^{i-j}$ times its load at $i$ for cut $j<i$, so exterior load summed over earlier cuts is at most $3K$. Hence $8L+3K\ge K(7i/12)$, giving $L\ge112i-576\ge16i$ when $i\ge6$. The enlarged prefix family therefore has total weight at most $C\tau^i e^{-c(i+t)}$ for a fixed start and $L\ge t$, by the same interpolation as (7). This allows arbitrary pieces for $i<6$, including a one-vertex prefix at $i=0$. Reversing the argument at the last usable cut $j$ gives the identical bound with $i$ replaced by $n-1-j$. Interior pieces use the two-sided proof of (7) with these ordinary line loads. All cutting comparisons for a bounded number of slabs cost only fixed constants, since the sum of vacancy discounts at each side of every actual cut is bounded by $K$.

## 6. Summing over starting distances

First apply (5) for a single loop. Since $W(C)\le2X$, its law conditional on a short mark at zero satisfies
$$
 \Pr\{W(C)\ge u\mid X_0=1\}
 \le C e^{-c u/\sqrt H}+O(H^C\beta^H/\rho_H).
$$
Here the exceptional term is exponentially small and we used the assumed lower bound on $\rho_H$. In particular the mean span is $O(\sqrt H)$ since spans are at most $6H$.

For each $1\le d\le40H$ compare the independent single-loop draws at $0,d$ to their occurrence together in the same overlay. Separate the event
$$
 E_d=\{\max(W(C),W(D))>d/2\}.
$$
In the independent law $\sum_d\Pr(E_d)=O(\sqrt H)$ by the mean span bound. In the joint law sum the **unconditional** label probabilities of the pairs in $E_d$ over all these offsets. At every usable cut with crossing gap $k$ one has
$$
 k\le d+W(D)\le3\max(W(C),W(D))\le6X
$$
on $E_d$. Therefore the accounting in Section 2 and (5) give for the total
$$
 C\frac{\tau^{2H}}{H}\sum_{k=2}^{46H}e^{-c k/\sqrt H}
       +O(H^C\beta^{2H})=O(\sqrt H\,\rho_H^2). \tag{10}
$$
The offsets are not summed a second time, since the lifted paths determine both minima.

Off $E_d$ the supports are disjoint at graph distance at least $d/2$, including across the far horizontal seam. For any such fixed pair, conditioning on the first loop deletes its sites. The vacancy comparison over the at most $12H$ sites of the second loop bounds the absolute log ratio of the joint probability to the product of the two marginals by $C H q^{d/2}$. For $d\ge A_0\log H$ with sufficiently large fixed $A_0$, this gives a summable total error after normalizing by $\rho_H^2$.

For smaller $d$ we must also bound the joint contribution **off** $E_d$, where a logarithmic comparison alone need not be small. Then $k\le d+W(D)\le3d/2$ at every usable cut, so summing all these pairs at once uses (5) only for $k\le(3/2)A_0\log H$. Their normalized mass is $O(\log H)$, as is that of the corresponding products. Together with (10) this proves the first assertion in (2). The other follows from $(g-1)^2/(g+1)\le|g-1|$ for $g\ge0$ and the exclusion of neighbors.

This argument supplies an upper bound at the diffusive scale. It does not show whether the normalized discrepancy stays bounded or diverges.
