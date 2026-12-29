# Vertical winding through a specified vertex

**Candidate bound · 29 December 2026.** Consider the [even honeycomb torus](boundary.md) with horizontal weight $u>0$, vertical weight $v>0$, unit monomer weight, even $H,N\ge4$. The main estimate also holds after **arbitrary vertex and edge deletions**. Write

$$
t=\frac{\sqrt{1+v}+1}{\sqrt{1+v}-1},\qquad \sigma=t^{-1}.
$$

Draw two independent weighted matchings on the remaining graph. Let $W$ count the simple cycle components of their overlay with odd vertical winding. In fact the estimates below work for every nonzero vertical winding. Then for any specified vertex $z$,

$$
\Pr(z\text{ lies on such a cycle})\le\frac{2u+vt}{2}\sigma^H,
\qquad \mathbb E W\le\frac{vN}{4}\sigma^{H-1}. \tag{1}
$$

At unit activities $\sigma=3-2\sqrt2\approx0.171573$, so the first bound is at most $4\sigma^H$. This improves the $8(1/4)^H$ estimate used for arbitrary residual graphs in the [spatial argument](spatial.md). The [more restrictive bound on the limiting rate](bridges.md) still gives a smaller base for the full lattice at unit activities.

## 1. Two different weights on the two colours

Use even and odd for the parity of $x+y$. An upward edge starts at an even site. For a directed step let $d$ be $+1$ up, $-1$ down or zero horizontally, with the same convention through a periodic seam. At a vertex $z$ of a finite remaining graph $G$, put $r=Z(G-z)/Z(G)$ and $r_y=Z(G-z-y)/Z(G-z)$ for a neighbour $y$. If the incident weights are $w_y$, then $r^{-1}=1+\sum_y w_y r_y$.

Set $f_{\rm even}(x)=x$ and $f_{\rm odd}(x)=x(1-x)$. The point of these two choices is the inequality

$$
r^2\sum_y w_y t^{d(z,y)} f_y(r_y)\ \le\ f_z(r). \tag{2}
$$

At an odd site every tilt is at most one. The sum without the tilts is exactly $r(1-r)$ after multiplication by $r^2$. At an even site subtract $\sum w_y r_y$ from the sum before multiplication. Each horizontal contribution is nonpositive. At most one edge goes up. Its excess is bounded by

$$
v\max_{0\le s\le1}\{ts(1-s)-s\}=\frac{v(t-1)^2}{4t}=1.
$$

Thus the sum is at most $1/r$, as required. No division by the odd function is needed at an isolated vertex. The same argument allows smaller vertical weights, arbitrary nonnegative horizontal weights and an arbitrary bipartite graph with this orientation rule, taking the local edge-weight sums in (1).

For a simple path $P$ with fixed start, let $D(P)$ be its signed vertical displacement. Consider a family of paths ending on even vertices, no path a strict initial segment of another. Then

$$
\sum_P t^{D(P)}
\left(\prod_{e\in P} w_e\right)
\left(\frac{Z(G-V(P))}{Z(G)}\right)^2\le f_{\rm start}(r). \tag{3}
$$

To prove this, expand the finite tree of path prefixes. The squared ratio is the product of successive squared vacancy ratios, deleting each visited vertex. A terminal contributes $r^2\le r$ since it is even. Sum over possible continuations using (2) from the leaves back to the root. Discarding children decreases the sum. Fixed target families have the required property because a simple path cannot visit a target and then return.

## 2. Cutting in the direction of winding

Orient each qualifying cycle so that its displacement is positive. Fix one possible directed edge $e$ from an even vertex to an odd vertex. Cutting a cycle traversing $e$ in this direction gives a simple path from its odd endpoint back to its even endpoint, of displacement at least $H-d(e)$. For each specified simple cycle $C$ the occurrence probability is
$2(\prod_{a\in C}w_a)[Z(G-V(C))/Z(G)]^2$ by the two possible alternating assignments to the matchings. Equation (3) and $f_{\rm odd}\le1/4$ give

$$
\Pr(e\text{ is used in that direction})\le (w_e/2)t^{d(e)-H}.
$$

At a specified even vertex use its outgoing edge, at an odd vertex its incoming edge. Summing proves the first inequality in (1). Each counted cycle has at least $H$ upward steps. Summing over at most $HN/2$ possible upward edges proves the second inequality. Horizontal winding and extra vertical turns cause no ambiguity. The argument counts signed displacement on a lifted path without requiring a horizontal gap.

## 3. The open strip and the pressure

Return to the unmodified torus. Let $H=2L$ and use the [row trace and cover identity](boundary.md). With $x_2=\lambda_2/\lambda_1$ for the positive semidefinite two-row matrix and $E_1$ the full-table relative Frobenius error,

$$
2^{-N/2} x_2^L\le E_1^2\le\Pr(W>0)\le\frac{vN}{4}\sigma^{2L-1}.
$$

At **each fixed width**, taking $L$th roots and sending $L$ to infinity gives $x_2\le\sigma^2$. For unit activities this gives $17-12\sqrt2<0.02944$, improving the earlier $1/16$. This estimate uses neither an entropy value nor a fit of the second eigenvalue.

The strip correction $\Delta_H=p_H-Hh$ also satisfies

$$
\limsup_{H\to\infty,\ H\ {\rm even}}\frac{\Delta_H}{\sigma^H}\le \frac{v}{8\sigma}. \tag{4}
$$

Choose a fixed even $K$ with $a^{K/2}<\sigma$, where $a=1-1/(1+2u+v)$, and take $N=KH$. Write $F=F_N(L)$, $F'=F_N(2L)$ and $P=\Pr(W>0)$. The preceding bound gives $P=O(N\sigma^H)=o(1)$. From $-\log(1-P)=2F-F'$ and $F'\le F$ we have $F=O(N\sigma^H)$. The spectral bound gives $F'\le\sigma^H(e^F-1)=o(N\sigma^H)$. Thus $2F=P+o(N\sigma^H)$. The [locality estimate](boundary.md) gives $F/N=\Delta_H+o(\sigma^H)$, proving (4). In particular the proposed ratio limit, when used, has $\tau\le\sigma$ for every fixed positive $u,v$.

## 4. Improved unit-activity Poisson estimates

For the exact notation of [spatial.md](spatial.md), put $r=\sigma^H$ with $\sigma=3-2\sqrt2$ and $\delta=138Hr$. With the same scopes as (A) and (1) there, the proposed improved bounds are

$$
\begin{aligned}
\max\{d_{\rm TV}(\mathcal L(W),{\rm Pois}(\nu_N)),|\operatorname{Var}(W)/\nu_N-1|\}
&\le144Hr &&(H,N\ge4),\\
d_{\rm TV}(\mathcal L(\Xi),\bigotimes_j{\rm Pois}(2\Delta_H))
&\le 1700HrN\Delta_H &&(H\ge8,\ N\ge100H).
\end{aligned}
$$

Here are all the changes to that proof. The ordinary length tail $8\cdot2^{-m}$ remains in use for very long cycles. Its height-only counterpart can now be replaced by (1) in **both** the original and the conditioned graph.

1. The expected short count is at most $2Nr$ by the rooted bound and the minimum length $2H$. In §2 take a band of radius $8H$ about the chosen loop and enlarge it to $9H$ for the vertex count. Its width is at most $12H+18H=30H$. Two overlays give at most $2(30H)H(4r)/(2H)=120Hr$ expected cycles in contact. Outside the original band the expected discrepancy is at most $144H(3/4)^{8H}\le18Hr$ for $H\ge4$.
2. In §5 the long-cycle cost $256H16^{-H}$ is at most $5Hr$ for $H\ge4$. This gives the first claim. The stronger bound on $x_2$ implies $F_N(2L)\le r(e^{F_N(L)}-1)$ as needed in §4 of the spatial argument.
3. At $H\ge8$, $\delta<0.05$, $r\le\delta/100$ and $\mu_{100H}\le200Hr<0.1$. The three comparisons to $r$ in §4 of the spatial argument continue to hold, using $0.17<\sigma<0.172$. The unchanged interpolation, logarithm and intensity comparison give $|\mu_N/D_N-1|\le4\delta$, $|\nu_N/D_N-1|\le4\delta+r$ and spatial error at most $6\delta D_N\le1700HrN\Delta_H$.

Run `python3 problems/honeycomb/verification/test_tilt.py`. The rational checks include the constants across all heights, the path sum on weighted deleted graphs and direct finite cycle counts. They do not verify the limiting proof. At $H=16$ the new scalar bound is below $1.31\cdot10^{-9}$. As with the [earlier separation example](exclusion.md), its comparator uses the true finite mean. The improved sufficient condition $NH\sigma^H\Delta_H\to0$ still leaves a gap above the necessary condition $N\Delta_H^2\to0$.
