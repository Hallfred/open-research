# The spatial threshold is set by a square root of the height

**Candidate theorem · 29 December 2026.** At unit activities the answer proposed here to the [sufficiency question](../../discovery/candidates/winding.md) is **no**. The proof concerns the columns where winding loops begin. A separate Poisson approximation for their total count is [uniformly accurate](tilt.md). Independent mathematical review is needed.

## Statement

Take the even $H$ by $N$ periodic honeycomb lattice with $N\ge100H$. Overlay two independent uniform matchings. Mark every odd vertical cycle at the first occupied column following its gap, using column zero for a full horizontal projection. Let $D$ be the total variation distance between the vector of counts and independent Poisson variables of mean $2\Delta_H$ each, where $\Delta_H$ is the excess log count per column above the bulk value. Write $D_*$ for the infimum of this distance over all deterministic Poisson mean vectors. As $H$ increases through even integers, put
$$
 \lambda_{H,N}=N\sqrt H\,\Delta_H^2\asymp N\tau^{2H}/\sqrt H .
$$
We propose
$$
 \boxed{\quad D\to0\quad\Longleftrightarrow\quad D_*\to0
 \quad\Longleftrightarrow\quad\lambda_{H,N}\to0 .\quad}
 \tag{1}
$$
If $\lambda_{H,N}\to\infty$ then $D_*\to1$. In particular the old hypothesis $N\Delta_H^2\to0$ allows distances tending to one.

Here is the finite estimate behind (1). Work on the **reference torus** $N_H=256H$, with the [pair criterion's](pair-criterion.md) cutoff of $12H$ sites per loop. Write $\rho_H$ for its short mark probability, $p_{H,d}$ for the probability of short marks at both $0,d$, and $g_d=p_{H,d}/\rho_H^2$. Then
$$
 \boxed{\quad J_H=\rho_H^2\sum_{d=1}^{40H}
    \frac{(g_d-1)^2}{g_d+1}\asymp\sqrt H\,\rho_H^2 .\quad}
 \tag{2}
$$
For integer $w$ with $(\log H)^2\le w\le\sqrt H$ we also get
$$
 \sum_{d=1}^{w}g_d\le C\frac{w^3}{H}
                      \log^2(2\sqrt H/w).
 \tag{3}
$$
All logarithms are natural. Constants are independent of $H,w$ and need not be small. For fixed $d\ge2$, this gives $g_d=O((\log H)^8/H)$ by using $w=\lceil(\log H)^2\rceil$. Thus the early [contact values](contact.md) above one at heights 4, 6 and 8 are compatible with eventual suppression. Combined with [the pair rate](pair-rate.md), the proposed result is $g_d\to0$ but $g_d^{1/H}\to1$ at these fixed distances. There is no claim that the logarithms are optimal.

## 1. Inputs and scale selection

- The [local covariance estimates](row-local.md) and [slab argument](slab-load.md) give $\rho_H\sim2\Delta_H$ and $\rho_H\asymp\tau^H/\sqrt H$.
- The [range and chaining proof](pair-chaining.md) gives the upper bound in (2). We use its equations (5), (9a), (9b) and the translation accounting of Section 2.
- [Survival beside a wall](wall-survival.md) gives a cost for each terminal near a boundary. The [weighted comparison](soft-wall.md) applies this cost to a pair without changing the ordinary matching environment to a free half-plane.

Use the notation
$$
 t=w/\sqrt H,\qquad L=\log(2/t),\qquad
 r=\left\lfloor w^2/(A^2 L^2)\right\rfloor
$$
where $A$ is a sufficiently large fixed constant. For all large $H$, uniformly over the stated $w$, $r\ge c_A(\log H)^2$, $r\le H/8$, $w\ge\sqrt r$, and $H/r\le C_A t^{-2}L^2$. The first estimate uses $w\ge(\log H)^2$ and $L\le\log H$. We let $H$ grow after fixing $A$.

Orient the two short loops positively. A usable cut is crossed once by each loop and has combined cyclic load at most 1536. Apart from pairs with total mass $O(H^C\beta^{2H})$, $\beta<\tau$, at least $H/24$ cuts are usable. At each such cut lift the two paths so the first crossing is at zero and the second at gap $k$, $2\le k\le46H$. The tuple starts at columns $(0,k)$ in row 1 and ends at the same columns in row $H$. Denote by $\mu_k$ the plane measure on those slab paths, with the seam load bound, multiplied by $H/\tau^{2H}$. It is a finite measure of uniformly bounded mass. We never divide by its total. The plane weights compare with the torus weights by a constant at every usable cut.

## 2. Exceptions when looking near the minimum

Call the pair irregular if either of the following occurs.

- Some two sites of the **same** loop within circular row distance $r$ have horizontal separation at least $w$ in its compact lift.
- Some cyclic interval of $r$ successive row boundaries contains fewer than $r/200$ usable cuts.

For a given cut, these cyclic events are intrinsic to the lifted tuple closed by its seam. In $\mu_k$ their combined mass is at most
$$
 \eta=C(H/r)\exp[-c w/\sqrt r]+CH e^{-cw}+CH^2e^{-cr}.
 \tag{4}
$$
Indeed these are (9a) and (9b) of the range argument. For an interval meeting the seam, use the longer ordinary piece of length at least $r/2$ for the density estimate. For the displacement estimate split at the equal endpoint columns as in (9a). Since $w/\sqrt r\ge A L$, choosing $A$ so $cA\ge16$ for the first term gives $\eta\le C_A t^{10}$. The other two terms are smaller than every inverse power of $H$.

It would be wasteful to charge (4) separately at every possible gap. When the minima differ by at most $w$, at every usable cut we have
$$
 k\le w+W(C_2)\le w+2X,
$$
where $C_2$ denotes the right loop, $W$ is its span and $X$ the largest displacement of either path from its own starting column. Equation (5) of the range proof thus gives a second bound $C\exp[-c(k-w)_+/\sqrt H]$ for the restricted mass. Use the geometric mean of the two estimates. After summing over $k$ the bound is $C\sqrt H\sqrt\eta\le C_A\sqrt H\,t^5$. This bounds the contribution to $\sum_{d\le w}g_d$ up to a fixed constant by counting all usable cuts. Explicitly, translate over $N_H$ possible first columns, divide by $N_H$ and the lower bound $H/24$ on multiplicity, and sum over $H$ choices of cut and at most $N_H$ choices of origin. The factor $4$ for colors and the bounded ratio $\tau^{2H}/(H\rho_H^2)$ are harmless. The paths determine the minima, so no further sum over distances is due. The exponentially small high-crossing exception divided by $\rho_H^2$ is absorbed by the same estimate.

## 3. A regular pair has many cuts close to the wall

Lift the minima to $m,m+d$ with $1\le d\le w$. Take any row $y$ where the right loop attains its minimum. Consider the $r$ boundaries with lower rows $y,\ldots,y+r-1$ cyclically. At each usable one the right crossing column is at most $m+d+w$ by regularity, comparing its lower endpoint with the chosen minimum site. The [order at common cuts](pair-chaining.md#2-cuts-with-controlled-load) puts the left crossing strictly to its left. Thus both crossing columns lie in $[m,m+2w]$. There are at least $r/200$ such cuts. In coordinates rooted at the left crossing of any one of them,
$$
 2\le k\le2w,\qquad \text{both paths stay in }x\ge-2w .
$$
The latter holds globally because the common minimum $m$ is at most $2w$ to the left of the chosen origin.

Fix the gap. Sum the plane weights of the pairs obeying this restriction, keeping their length cap. Apply [the wall comparison, equation (4)](soft-wall.md) after moving the origin of horizontal distance to the wall. This costs a bounded factor and replaces each single-path sum by the sum with the wall relaxed another $2B$ columns, plus $H^{-16}$ times the unrestricted sum. Here $B=\lceil200\log H\rceil$. Both ends of every single path, in either pairing, have distance at most $4w+2B=O(w)$ from the relaxed wall. Their vertical separation is $H-1$. By [wall survival, equation (1)](wall-survival.md), and the unconditional local upper bound, each of the four sums is at most
$$
 C\frac{\tau^H}{\sqrt H}\left(t^2+H^{-16}\right)
 \le C'\frac{\tau^H}{\sqrt H}t^2 .
$$
Returning to the two-path inequality gives a bound $C t^4$ in $\mu_k$ units. The comparison needs only an upper bound and allows dropping the slab restriction on the single paths.

Now count just the indicated near-minimum cuts. Instead of at least $H/24$ we have at least $r/200$ choices of root, at a cost $O(H/r)$. There are at most $2w$ gaps. Including the irregular contribution, the normalized sum is bounded by
$$
 C_A\big[\sqrt H\,t^5+(H/r)w t^4\big]
 \le C'_A w t^2 L^2 .
$$
This proves (3).

## 4. Consequences for the spatial law

Choose $w=\lfloor\varepsilon\sqrt H\rfloor$ with $\varepsilon>0$ fixed so small that (3) gives $\sum_{d\le w}g_d\le w/4$ for all large $H$. This is possible since $\varepsilon^2\log^2(2/\varepsilon)\to0$. At least half of those distances have $g_d\le1/2$, each contributing at least $1/6$ to the normalized pair discrepancy. This proves the lower bound in (2). Apply the [two-point criterion](pair-criterion.md) to get (1) and the assertion about divergence.

There is also a direct observable for a counterexample, independent of the general likelihood argument. Take $N$ the nearest even integer to $H^{3/4}\tau^{-2H}$ and $w=\lfloor H^{1/3}\rfloor$. Then
$$
 N\Delta_H^2\asymp H^{-1/4}\to0,\qquad
 N\sqrt H\,\Delta_H^2\asymp H^{1/4}\to\infty .
$$
Test for **any two distinct occupied columns within circular distance $w$**. The probability under the actual process tends to zero. For short marks the union bound, the reference-to-target comparison of [Section 1](pair-criterion.md#1-size-and-locality-estimates) and (3) cost at most
$C N\rho_H^2(w^3/H)\log^2(2\sqrt H/w)=O(H^{-1/4}\log^2 H)$.
All omitted long marks together cost at most $8HN2^{-12H}=o(1)$.

In the independent Poisson prediction the event has probability tending to one. Use disjoint blocks of $w$ sites. Each has probability at least $c w^2\Delta_H^2$ of exactly two occupied sites, by the binomial law with success probability $1-e^{-2\Delta_H}$ and $w\Delta_H\to0$. The expected number of successful blocks is at least $c' Nw\Delta_H^2\asymp H^{1/12}$ and the blocks are independent. This gives a probability gap tending to one for a specified observable. The optimization argument in the pair criterion covers unequal means. Section 5 gives a second proof for that case.

At the scale $\lambda_{H,N}\asymp1$, a limiting distance as a function of a continuous parameter would require additional profile information. Neither (2) nor (3) evaluates that profile.

## 5. A second test allowing arbitrary intensities

Here is a direct check of necessity in (1). It uses only the single-count variance in [equation (6) of the criterion](pair-criterion.md), the rooted tail, locality and (3). The general likelihood formula is unnecessary for this direction.

Write $\rho=\rho_H$ and consider first $N\sqrt H\rho^2\to\infty$. Retain a prefix of
$$
 n=\min\{N,\lfloor H^{1/4}/(\sqrt H\rho^2)\rfloor\}
$$
sites. Set $s=n\sqrt H\rho^2$ and partition the prefix into complete blocks of $w=\lfloor\sqrt{H/s}\rfloor$ sites, ignoring the remainder. Then $s\to\infty$, $s\le H^{1/4}$ and $w\ge(\log H)^2$ eventually. In the true process the probability of two or more marks in any one block is at most
$$
 Cn\rho^2(w^3/H)\log^2(2\sqrt H/w)+8Hn2^{-12H}
 = O(s^{-1/2}\log^2(2s))+o(1).
$$
Short marks at a given site are unique. Each longer mark in the prefix requires a loop vertex there, so the tail bound needs only the prefix length even on extremely wide tori.

For arbitrary independent Poisson counts, let $M$ be the total mean on the complete blocks. If $M<n\rho/2$, compare the total count with $3n\rho/4$. The true short count has mean $(1+o(1))n\rho$ and variance $O(n\rho)$, and the product count has variance $M$. Thus the test separates by Chebyshev. Otherwise write $b=\lfloor n/w\rfloor$. By concavity of $\log(1+x)$ the probability of no block with two or more marks is at most
$$
 e^{-M}(1+M/b)^b\le\exp[-M^2/(2(b+M))]\le\exp[-c n w\rho^2].
$$
Here $w\rho\to0$, and $nw\rho^2\asymp\sqrt s\to\infty$. The bounds are uniform in the intensity vector.

On a subsequence with $a\le N\sqrt H\rho^2\le A$ for positive constants $a,A$, take $n=N$ and $w=\lfloor\varepsilon\sqrt H\rfloor$. The same alternatives give a limiting lower bound on distance of at least
$1-e^{-ca\varepsilon}-C A\varepsilon^3\log^2(2/\varepsilon)$,
positive for sufficiently small fixed $\varepsilon$. This excludes convergence to zero whenever the parameter fails to tend to zero. The upper bound still uses the approximation argument of the pair criterion.
