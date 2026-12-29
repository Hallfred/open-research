# A quantitative spatial law for odd winding loops

**Candidate theorem · 29 December 2026.** This argument developed during AI-assisted work on the [open strip](boundary.md). It needs independent mathematical review. The constants below are intentionally loose. The proof uses no numerical estimate of the bulk entropy, correlation rate or prefactor.

## Two claims

Use the even $H$ by $N$ honeycomb torus at unit activities. Draw two independent uniform matchings. In their superposition count each simple cycle with odd vertical winding once. Call the total $W$ and its true expectation $\nu_N$. Here and throughout the height is implicit in the notation.

**Total count.** For any even $H,N\ge4$, with no restriction on aspect ratio, we propose

$$
\max\left\{d_{\rm TV}(\mathcal L(W),{\rm Pois}(\nu_N)),\,
\left|\frac{\operatorname{Var}W}{\nu_N}-1\right|\right\}
\le337H4^{-H}. \tag{A}
$$

This concerns the law of one number. It allows arbitrarily large means, but requires knowing the actual expectation to use as a prediction.

**Positions.** Mark each cycle missing some column at the first column of its occupied horizontal arc, proceeding in the positive direction after the empty gap. This is unique because the projection is connected and proper. For a cycle visiting every column use any deterministic occupied column. Write $\Xi$ for the vector of counts by marked column. The upper estimate still works if the mark of a cycle longer than $12H$ is any occupied column. The [exclusion lower bound](exclusion.md) uses the specified rule for every proper arc.

Let $\Delta_H=p_H-Hh$ as in [boundary.md](boundary.md). Put $D_N=2N\Delta_H$. We propose the following bound in total variation (supremum over events), for even $H\ge8$ and even $N\ge100H$.

$$
d_{\rm TV}\left(\mathcal L(\Xi),\ \bigotimes_{j=0}^{N-1}{\rm Pois}(2\Delta_H)\right)
\le \min\{1,\ 4100 H 4^{-H}N\Delta_H\}. \tag{1}
$$

Thus counts in **any disjoint sets of columns**, fixed before observing the matchings, have the same error bound against independent Poisson counts with means $2\Delta_H$ times their cardinalities. Summing over all columns recovers $W$. The independent Poisson measure allows repeated marks.

- At $N\Delta_H\to s\in(0,\infty)$ the total tends to $\mathrm{Pois}(2s)$ and locations scaled by $1/N$ converge to a homogeneous Poisson process on the circle. For the latter assertion one may couple each discrete uniform mark to a continuous uniform mark within $1/N$.
- If $N\Delta_H\to\infty$, then $(W-\nu_N)/\sqrt{\nu_N}$ converges in law to a standard normal. One may replace both occurrences of $\nu_N$ by $D_N$ if $N\Delta_H=o(16^H/H^2)$. See §5.
- The [spectral Poisson law](boundary.md) has mean $s$ under a different sampling rule. A limit for the probability of **no** physical loop cannot by itself establish (1).

Here $H$ tends to infinity. The regimes with positive or growing $N\Delta_H$ eventually meet the aspect condition by the elementary exponential upper bound on $\Delta_H$. Equation (1) gives no useful estimate at height four.

## 1. Two estimates from the same vacancy recursion

All vertex-deleted graphs below have maximum degree three. Let $r_G(z)=Z(G-z)/Z(G)$, with $Z$ counting all matchings. Put $a=3/4$. The [ordinary log recursion](boundary.md) gives $1/4\le r\le1$ and error $(\log4)a^d$ for agreeing balls of radius $d$.

For the sharper estimates use the message $\phi(x)=\tfrac12\log(x/(2-x))$ of [Sinclair, Srivastava, Štefankovič and Yin, §5, (14)](https://arxiv.org/pdf/1410.2595). Its derivative is $1/[x(2-x)]$. With children $u_i$, sum $s=\sum_i u_i$ and output $r=(1+s)^{-1}$, the sum of absolute derivatives in message coordinates is

$$
\sum_i \frac{\phi'(r)r^2}{\phi'(u_i)}
=\frac{2s-\sum_i u_i^2}{1+2s}.
$$

It is at most one at the root. After deleting the parent, at most two children remain. Then $\sum u_i^2\ge s^2/2$ gives a bound $1/2$ by $(s-1)^2\ge0$. The log and message coordinates are Lipschitz equivalent on $[1/4,1]$.

**Rooted cycle tail.** In any such graph the probability of a cycle of length at least $m\ge4$ through a specified vertex is at most $8\cdot2^{-m}$. A specified even cycle of length $k$ has probability $2[Z(G-C)/Z(G)]^2$. Count its two orientations as two paths starting at the vertex, each with $k-1$ steps followed by a forced closing edge. For each path its weight is $\prod_{i=0}^{k-1}r_i^2$, where the ratios use successive deletions along the path. The product of message derivative magnitudes along these same steps telescopes to this weight times $\phi'(r_0)/[\phi'(r_{k-1}) r_{k-1}^2]\ge1$. Summing over all simple paths, even those that do not close, gives at most $2^{2-k}$. Sum the geometric series. This argument remains valid on the graph left after deleting any prescribed cycle.

**Uniform spectral estimate.** For the row eigenvalues of [boundary.md](boundary.md), $x_2=\lambda_2/\lambda_1\le1/16$ at each width. Indeed fix $N$ and let the open depth $L$ tend to infinity. The two exposed rows are at distance at least $2L-3$, since a simple path cannot take two consecutive vertical edges. For each incoming mask $I$ and outgoing mask $J$, compare $R_L(I,J)/R_L(\varnothing,J)$ to the same quotient with $J$ empty. Delete $I$ one vertex at a time. Prior deletions do not reduce distances. For each ratio the comparison balls agree through depth $2L-4$, so message contraction makes the log discrepancy $O_N(2^{-2L})$. The rank-one product $R_L(I,\varnothing)R_L(\varnothing,J)/R_L(\varnothing,\varnothing)$ thus has relative Frobenius error $O_N(4^{-L})$. Since $E_1^2\ge x_2^L/2^{N/2}$, taking $L$th roots proves the assertion. The constant in the error can depend on $N$ because the root limit is taken first.

For $L=H/2$ and $r=4^{-H}$ this implies

$$
0\le F_N(2L)\le\sum_{i>1}x_i^{2L}
\le r(e^{F_N(L)}-1). \tag{2}
$$

## 2. Conditioning on one cycle

Let $\xi$ be the vector of presence indicators for all **labelled** short odd cycles (length at most $12H$). Put $\mu_N=\sum_C p_C$ with $p_C=\Pr(\xi_C=1)$. Since the cycles present in a sample are vertex-disjoint and have length at least $2H$, summing the rooted tail over vertices gives

$$
\mu_N\le4N r,\qquad
\Pr(\text{some longer cycle})\le \alpha_N:=8HN\,2^{-12H}.
$$

Here an odd vertical winding takes at least $2H$ steps. For each short cycle $C$ let $\xi_C^!$ denote the whole vector conditioned on its presence with that one atom removed. Its distribution is the short-cycle process of two independent matchings on $G-C$, padded with zeros for all labels intersecting $C$.

**Deletion coupling.** Couple a uniform matching on $G$ and one on $G-z$. Sample the status of $z$ in the former. If vacant, use the same residual matching. If matched to $y$, recursively couple matchings on $G-z$ and $G-z-y$ and add $zy$ to the latter to complete the matching on $G$. These choices give the right marginals by the deletion recursion. Changed edges lie along one path, with probability at most $a^j$ of reaching step $j$. To delete multiple vertices compose these couplings by sampling the next matching conditional on the current one using each pair's conditional kernel. Each intermediate marginal is uniform. Use independent couplings in the two colours.

A prescribed cycle of length $m\le12H$ projects to a connected arc of at most $m$ columns, possibly the whole circle for small widths. Take a band of radius $5H$ about this projection. Each odd cycle meeting this band has **at least $2H$ distinct vertices** in the band of radius $6H$ by walking along it up to $H$ steps each way from a point of contact. In either overlay these cycles are disjoint. The enlarged band has at most $H(m+12H)$ vertices. Summing the rooted tail and dividing by $2H$ bounds the expected number of such cycles in the two processes together by $8(m+12H)r\le192Hr$.

A differing cycle entirely outside the smaller band has a changed edge there. Charge it to the new endpoint at a step of a deletion path reaching that edge, at distance greater than $5H$ from the starting projection. Each endpoint can support at most one cycle in each overlay. Two colours, two overlays and $m$ deletions give the cost $4m a^{5H+1}/(1-a)\le144Hr$ since $a^5<1/4$. In particular,

$$
\mathbb E\|\xi-\xi_C^!\|_1\le \delta:=336Hr. \tag{3}
$$

Importantly, this also bounds the cost for the indicators of **all** odd cycles provided the prescribed cycle is short. Neither the mark rule nor a lower bound on the width was used in (3).

## 3. From the coupling to a Poisson vector

Here is the short finite version of the [Stein point-process argument](https://www.sciencedirect.com/science/article/pii/030441499290073Y). For any event indicator $f$, retain each atom of $\xi$ independently with probability $t$ to get $T_t\xi$. Add an independent vector $Z_{1-t}$ of Poisson variables of means $(1-t)p_C$. Differentiate $\mathbb E f(T_t\xi+Z_{1-t})$ for $0<t<1$. Writing $\nabla_C f(x)=f(x+e_C)-f(x)$ gives

$$
\sum_C p_C\left(\mathbb E\nabla_C f(T_t\xi_C^!+Z_{1-t})
-\mathbb E\nabla_C f(T_t\xi+Z_{1-t})\right).
$$

The first term differentiates a single retention decision conditional on presence. The second follows by differentiating the Poisson series, absolutely convergent with its derivative for these finite means. Couple the thinnings on common atoms and share the added Poisson vector. A different retained atom occurs with probability at most $t\delta$ by (3). Each difference of increments has magnitude at most two. Integrating $2t\delta\mu_N$ from zero to one gives total variation at most $\delta\mu_N$.

The shift $(x,y)\mapsto(x+1,y+1)$ preserves the graph and winding parity, and moves every short mark one column. Poisson counts grouped by column therefore have identical means $\mu_N/N$. Adding back the long cycles gives

$$
d_{\rm TV}(\mathcal L(\Xi),\ \bigotimes_j {\rm Pois}(\mu_N/N))
\le \delta\mu_N+\alpha_N. \tag{4}
$$

## 4. Identifying the intensity at all widths

A bound using $1/\Pr(W=0)$ can become uninformative at large means. We determine the intensity first on a torus with $n=100H$ columns, then use locality to change width. All quantities in this section are finite. Let $b_m=(\log4)a^{m/2-1}$.

The [zigzag lower bound](boundary.md) gives $\Delta_H\ge256^{-H}/4$. The following inequalities hold for $H\ge8$. A [rational endpoint check](verification/test_spatial.py) uses $\log4<2$ and checks monotonicity of the majorants.

$$
\begin{aligned}
&\delta<0.05,\quad \mu_n\le400Hr<0.1,\quad r\le\delta/100,\\
&\alpha_N/D_N\le16H\,16^{-H}\le r,\qquad
4Hn b_n/D_n\le8H\,256^H b_n\le r,\\
&24H(\log4)a^{30H}\le r.
\end{aligned}
$$

For clarity, $\alpha_n\le rD_n$ alone would need control of $D_n$ for a void bound. Instead the direct tail $800H^2 2^{-12H}<0.01$ and the first-moment bound give $v_n:=\Pr_n(W=0)>1/2$. Also $e^{-\mu_n}>1/2$. Write $F=F_n(H/2)$. The cover identity gives $-\log v_n=2F-F_n(H)$, with $F\le-\log v_n<\log2$ by monotonicity. Hence $e^F-1\le2F$. From (1) of the boundary note, $|2F-D_n|\le 4Hn b_n$. This costs at most $rD_n$ by the displayed estimate. Using (2) here,

$$
|-\log v_n-D_n|\le rD_n+r(D_n+rD_n)\le3rD_n.
$$

Apply (4) to the void event, then use the Lipschitz constant two for log on $[1/2,1]$. We obtain $|\mu_n-D_n|\le 2\delta\mu_n+5rD_n$. Moving the $\mu_n$ error to the left gives $|\mu_n/D_n-1|\le(2\delta+5r)/(1-2\delta)\le3\delta$.

Now compare any $N\ge n$ to $n$. Short cycles anchored at column zero have exactly the same lifts to the slab $[0,12H]\times(\mathbb Z/H)$. Their probabilities are twice the squared vacancy products from successive deletion. At each step balls of radius $30H$ agree, since the enlarged slab occupies at most $72H+1$ columns. Log probabilities differ by at most $24H(\log4)a^{30H}\le r$. Summing positive terms and using translation gives

$$
e^{-r}\le\frac{\mu_N/N}{\mu_n/n}\le e^r,
\qquad |\mu_N/D_N-1|\le 4\delta.
$$

In the last inequality use $e^r-1\le2r$ and $r\le\delta/100$. Couple two homogeneous Poisson vectors by adding an independent vector to the one with smaller mean. The probability that anything is added is at most the difference in total means. The cost of replacing $\mu_N$ by $D_N$ in (4) is at most $4\delta D_N$. Together the error is at most $6\delta D_N\le4100 H 4^{-H}N\Delta_H$. This proves the claimed estimate subject to the derivations above.

## 5. A uniform result for the total count

Return to arbitrary even $N,H\ge4$. The unmarked count includes the long cycles. Pick an odd cycle $C$ with probability $p_C/\nu_N$, now over **all** lengths, and couple the original count to $W^s$, the count conditioned on that cycle. Indeed $\mathbb E f(W^s)=\mathbb E[W f(W)]/\nu_N$ by summing the individual indicators. This is size biasing. After removing that cycle from the second overlay the remaining count is $W^s-1$.

For a short chosen cycle, (3) gives conditional cost $\mathbb E[|W+1-W^s|\mid C]\le336Hr$. For any chosen cycle of length $m$, count changed vertices everywhere. One vertex deletion in one colour affects at most $1+\text{path length}$ vertices on the coupling path, with expectation at most $1/(1-a)=4$. Each vertex can support one cycle per overlay. Thus $16m$ bounds the cost for longer cycles. Two further estimates eliminate the unknown mean from the error.

- Summing the rooted tail over vertices gives $\sum_{|C|>12H}|C|p_C\le8HN\,2^{-12H}$.
- Each of the $N/2$ prescribed zigzags in [boundary.md](boundary.md) occurs with probability at least $256^{-H}$. By linearity $\nu_N\ge(N/2)256^{-H}$.

Consequently

$$
\mathbb E|W+1-W^s|
\le336Hr+256H\,16^{-H}\le337Hr.
$$

Apply the size-bias inequality in [Chen, Fang and Shao, (2.6)](https://arxiv.org/pdf/1207.1605). It bounds scalar total variation by $(1-e^{-\nu_N})\mathbb E|W+1-W^s|$. Also $\operatorname{Var}(W)/\nu_N-1=\mathbb E(W^s-W-1)$. This proves both parts of (A) by the same estimate.

For $N\ge100H$ and $H\ge8$, adding the expected long count, at most $\alpha_N$, to the estimate in §4 gives

$$
|\nu_N/D_N-1|\le4\delta+r.
$$

Thus as $H\to\infty$ the variance is asymptotic to $D_N$ uniformly in this range. Whenever $N\Delta_H\to\infty$, (A) and the Poisson central limit theorem yield the claimed normal limit with the exact mean. To centre at $D_N$ it suffices that $(4\delta+r)\sqrt{D_N}\to0$, as holds in the stated smaller regime. An error small in relative terms can still be many standard deviations.

## 6. Finite examples conditional on the proof

For a reproducible numerical prediction, apply (1) with total target mean exactly two and add the error of changing the mean. This uses the [height 4 to 28 cylinder brackets](necklaces.md). They have been regenerated locally. None of the following rows enumerates a torus of the stated width.

We can tighten the pressure comparison using the $1/16$ in §1. At one fixed width $n_0=1000$, let $b$ be the [existing upper bound](boundary.py) for $F_{n_0}(13)/n_0$. We have $n_0 b<1$. For $j=13,14$ locality gives $|F_{n_0}(j)/n_0-\Delta_{2j}|\le P=10^{-50}$. Use $16F_{n_0}(14)\le e^{F_{n_0}(13)}-1$ and $e^x-1\le x+x^2/(1-x)$ on $[0,1)$. Thus

$$
16\Delta_{28}-\Delta_{26}
\le17P+\frac{n_0 b^2}{1-n_0 b}\le10^{-42}.
$$

With $p_{j,-}$ and $p_{j,+}$ denoting pressure endpoints at height $j$, we get

$$
\frac{16p_{28,-}-p_{26,+}-10^{-42}}{211}
\le2h\le p_{28,+}/14.
$$

The upper endpoint uses $\Delta_{28}\ge0$. This bracket is an internal way of locating the crossover with few inputs. The project has [tighter entropy estimates](results.md). Subtract the resulting bounds for $Hh$ from $p_H$ with endpoints reversed, obtaining $[l,u]$ for $\Delta_H$. Choose $N=2\,\mathrm{round}(1/(l+u))$. By Poisson coupling the total error against a product with means $2/N$ is at most

$$
4100 H4^{-H}Nu+2\max(|1-Nl|,|1-Nu|).
$$

Run `python3 problems/honeycomb/verification/test_spatial.py` from the repository root. The last column rounds this upper bound **up** in parts per million. The same bound holds after summing counts over specified sectors.

| Height | Even width | Spatial TV upper bound (ppm) |
|---:|---:|---:|
| 8 | 83,617,816 | 500,489 |
| 10 | 5,226,567,612 | 39,101 |
| 12 | 319,858,643,808 | 2,933 |
| 14 | 19,292,397,044,382 | 214 |
| 16 | 1,151,347,020,735,900 | 16 |
| 18 | 68,157,791,820,108,072 | 2 |
| 20 | 4,009,233,418,194,904,706 | 1 |

The tests check arithmetic and monotonicity of the numerical bounds. They cannot establish the geometric or probability arguments.

## Scope and possible failure modes

The explicit bound uses unit activity, maximum degree three and the alternating geometry. In particular, weighting the row trace alone would not establish the point-process theorem at nonunit activities. The fixed-positive-weight [ratio result](boundary.md) is separate. The comparison with a narrower torus concerns the intensities of **short labelled** cycles. One cannot assume the full probability of no loops stays large throughout the stated window.

The [height-four calculation](loop-counts.md) compares entire count laws using transfer matrices. It tests the choice of centring on a finite example, outside the range of (1). The [exclusion argument](exclusion.md) gives a regime where the scalar Poisson estimate stays accurate and the joint distribution differs strongly from every product Poisson law. The scale of the transition remains to be determined.
