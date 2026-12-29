# Finite-height mass in slabs with bounded boundary loads

Candidate argument, 29 December 2026. Work at unit activity. Use the plane covariance identity, vacancy locality and rate $\tau$ of the [bridge argument](bridges.md). Use the vertex inequality in [the path comparison](path-cap.md). The sharper lower bound at the end uses the [Gaussian row tail](row-tail.md) for even columns and odd row number only.

For the winding application use the [pair criterion](pair-criterion.md) at even height $H$. The reference torus has $N_H=256H$ columns. Here $\rho_H$ is the probability of a marked odd vertical loop of at most $12H$ vertices at a given column. The [spatial comparison](spatial.md) gives $\rho_H\sim 2\Delta_H$, where $\Delta_H$ is the excess log count per column of the infinite cylinder over $H$ times the bulk entropy per vertex.

## Entire rows

For two distinct vertices put $C_{ab}=|\operatorname{Cov}(M_a,M_b)|$. Write $F(a,b)=C_{ab}$ off the diagonal and $F(a,a)=R_a^2$ on it, using the path of length zero. With $w(P)$ the squared plane deletion ratio, the two path identities needed here are

$$
\sum_{P:a\to b} w(P)=F(a,b),\qquad
\sum_{P:a\to b,\ v\in P} w(P)\le16 F(a,v)F(v,b).
$$

The second inequality also holds for repeated sites by $R_v\ge1/4$ and simplicity. Both sums use ordered simple paths with the indicated start. In particular $F\le1$.

Changing either endpoint to a neighboring vertex costs at most a factor 32. For example if $a'$ is adjacent to $a$, prepend $a'$ to each path avoiding it. This is injective and the weight falls by a factor of at most 16 by the vacancy lower bound. On paths visiting $a'$ apply the second inequality and $F(a,a')\le1$. Hence $F(a,b)\le32 F(a',b)$, and likewise at the terminal end.

Write $L_n$ for the full sum from $(0,0)$ to row $n$, with $n>0$. An arbitrary start at distance $n$ from a target row gives at most $32L_n$ for the corresponding sum. For an upward target translate the start to column 0 or 1 of row 0 by a parity-preserving translation and use the neighbor comparison. A downward target can first be reflected by $(x,y)\mapsto(x+1,-y)$, a graph symmetry.

Every path to row $m+n$ visits row $m$. Summing the vertex inequality there gives

$$
L_{m+n}\le512L_mL_n,\qquad m,n\ge1.
$$

Iteration at multiples of $n$ and the known root limit imply $L_n\ge\tau^n/512$. For odd $n$ let $g_n$ be the sum to even columns of row $n$. This is the positive sum in the reflection argument of the [bridge argument](bridges.md). The endpoint comparison from each odd column to the next even one gives $L_n\le33g_n$. The ratios $g_{n+2}/g_n$ are nondecreasing and tend to $\tau^2$, so $g_n\le g_1\tau^{n-1}$. For even $n\ge2$ use $L_n\le512L_{n-1}L_1$. Thus

$$
L_n\asymp\tau^n\quad(n\ge1),\qquad g_n\asymp\tau^n\quad(n\ \mathrm{odd}).
\tag{1}
$$

For distance zero the corresponding row sum of $F$ is at most one, by summing over all simple paths from the fixed initial site. In any graph arising after deletions,
$$
\sum_{\substack{P\text{ from }z\\|E(P)|\ge r}}w(P)\le q^r,\qquad q=3/4. \tag{2}
$$
Indeed at each current vertex $z$ stop with probability $R_z$, and for each neighbor $u$ step there with probability $R_zR_u(G-z)$ while deleting $z$. These choices sum to one, the survival probability is at most $q$ per step, and each fully stopped path has probability $w(P)/R_{\rm start}$. The same calculation in the infinite graph is justified by vacancy limits.

## A family of paths with controlled loads

Take $n$ large and odd. In the sum $g_n$, count each path once at every site of row $r$ visited. Its resulting total weight is at most
$$
C\tau^{|r|+|n-r|}\le C\tau^n
$$
uniformly in integer $r$, by summing the vertex inequality over that row and over the terminal sites, then applying (1) and the distance-zero bound. Therefore the weighted sum of
$$
D(P)=\sum_{(x,r)\in P}\big(q^{|r-1|}+q^{|n-r|}\big)
$$
is $O(\tau^n)$. Choose a fixed large $K$ so that paths with $D(P)>K$ cost at most $g_n/8$. Paths of more than $10n$ edges cost at most $q^{10n}=o(\tau^n)$ by (2) and $\tau>0.1108$. Take $A$ fixed and large enough that the Gaussian estimate
$$
\sum_{\substack{|x|\ge A\sqrt n\\x\ {\rm even}}} C_{(0,0),(x,n)}
\le C\tau^n e^{-cA^2}
$$
costs at most $g_n/8$. The remaining paths have mass at least $c_0\tau^n$ for some fixed $c_0>0$.

For each such path take its first arrival at row $n$, say $(z,n)$, and its last row-zero visit **before that arrival**, say $(a,0)$. The segment strictly after the latter through the former, called $M$, runs from $(a,1)$ to $(z,n)$ entirely in rows 1 through $n$. Only its last vertex lies on row $n$. In particular $a$ is even. Keep $(a,0)$ in the prefix $U$, and let $V$ be the possibly empty suffix strictly after $(z,n)$. With the usual convention for empty sets, exact telescoping of deletion ratios gives
$$
w(P)=w(M)\,w_{G-M}(U)\,w_{G-M-U}(V).
\tag{3}
$$

There is a uniform summable bound on the pieces discarded, even if the path returned many times to either boundary row outside $M$. Put $b=x-z$ for the horizontal displacement of the suffix, where $(x,n)$ is the original terminal site. For fixed $M$ and $b$, sum first over all possible suffixes for each prefix. A nonempty suffix starts at one of at most three neighbors of $(z,n)$ and has at least $\max(0,|b|-1)$ edges of its own. By (2), including the possible empty suffix, the weight sum is at most $5q^{|b|}$. The sum of the prefix weights in (3) is at most $q^{|a|}$ since it starts at $(0,0)$ and ends at $(a,0)$. This includes the one-vertex prefix. We only enlarged positive sums in passing to these estimates.

Translate $M$ by $-a$ and set $t=z-a$. Let $B_n(t)$ be the total plane weight of all such slab paths with start $(0,1)$ and end $(t,n)$, using at most $10n+1$ vertices, visiting row $n$ only at the last vertex, and with slab load $\sum(q^{r-1}+q^{n-r})\le K$. No condition on the original discarded parts enters $B_n$. Then
$$
c_0\tau^n\le5\sum_{a,b\in\mathbb Z}q^{|a|+|b|}
\sum_{|t+a+b|\le A\sqrt n} B_n(t).
\tag{4}
$$
Moreover $\sum_t B_n(t)\le C\tau^{n-1}$ by the row bound from an arbitrary start. Hence terms with $|a|+|b|>\sqrt n$ in (4) are $o(\tau^n)$. The remaining terms have $|t|\le(A+1)\sqrt n$. Summability of the outer factors shows that
$$
\sum_{|t|\le(A+1)\sqrt n} B_n(t)\ge c_1\tau^n. \tag{5}
$$
This uses both discarded displacements, irrespective of the total lengths of the discarded parts.

## Returning to a winding loop

Append one horizontal unit step to the right to each slab path. Its new endpoint on row $n$ has even vertex parity, so an upward join is legal. The extra vertex is fresh, costs at most a factor 16 in weight, and increases the slab load by at most two. The input is recovered by removing the last step. For an output displacement $u=t+1$ let $T_n(u)$ be the resulting total plane weight, restricted to the window of (5). Cauchy–Schwarz gives
$$
\sum_u T_n(u)^2 \ge c_2\tau^{2n}/\sqrt n .
$$

Take any two output paths with the same displacement. Reflect the second via $y\mapsto2n+1-y$. In rows 1 through $2n$ the paths join with an upward edge at column $u$ and close with a single upward seam crossing at column 0. If the desired even height is $2n+2$, insert two more rows at column 0 after the reflected path, stepping right then left on successive rows and joining upwards, so that the final seam crossing is again at 0. Both heights use a legally oriented seam. For all large $n$ the paths are simple, disjoint across the two blocks, and cannot wrap horizontally on the reference torus. Their total length is at most $2(10n+2)+4\le12H$. Cutting at the specified rows and orienting the seam step upward recovers the ordered choices. The locality comparison of the [bridge argument](bridges.md) costs a constant independent of $n$ because each block has load at most $K+2$, and the two optional rows have bounded load.

The sum of torus squared weights of short loops using a fixed upward edge as the only crossing of its row boundary is at most $\rho_H$. Indeed average the edge over all $HN_H/2$ choices, count at most $H$ such crossings per loop, and use $\rho_H=(2/N_H)\sum_C w(C)$ for all short labels. Hence for all large even $H$, taking $n$ to be the largest odd integer at most $H/2$,
$$
\rho_H\ge c\,\tau^H/\sqrt H.
\tag{6}
$$
Without the Gaussian estimate simply drop the terminal window in (4) and use $O(n)$ possible displacements by the length restriction. This proves $\rho_H\ge c\tau^H/H$ unconditionally on that estimate.

For the upper bound $\rho_H=O(\tau^H)$ one may use the single-loop bridge argument and its length tail, or the slab comparison directly. For example choose short labels of length less than $5H$ as in that note. A positive fraction of row boundaries are single crossings with fixed bounded load, by the same averaging used there. Cutting and comparing to the plane bounds their density by a constant times $L_{H-1}$ from an arbitrary start. The remaining density is $O((2\cdot0.3172)^{5H})=o(\tau^H)$ by the same winding estimate. Neither the lower nor the upper bound claims an exact prefactor.
