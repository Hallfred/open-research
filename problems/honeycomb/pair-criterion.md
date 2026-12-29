# A finite two-point criterion for the spatial threshold

**Candidate theorem · 29 December 2026.** This argument uses the rooted tail, geometric exclusion, and comparison of the short-cycle density to the pressure in the [spatial](spatial.md) and [exclusion](exclusion.md) notes. It needs independent mathematical review. It turns the [sufficiency question](../../discovery/candidates/winding.md) about laws on arbitrarily long tori into a question about pairs on a single torus of width linear in the height.

## Statement

Use even periods, unit activities, and two independent matchings. An odd vertical winding cycle is **short** when its length is at most $12H$. The mark of each proper horizontal arc is its first column after the gap. The full-projection exception can be marked at any occupied column. Write $\Xi$ for the counts by marked column and $X_j$ for the count at $j$ restricted to short cycles. Here $N\ge100H$, so $X_j$ is an indicator by [exclusion](exclusion.md).

Make the following finite calculations at **reference width $n=256H$**, regardless of target width $N$. Set $R=40H$ and

$$
\rho=\Pr_n(X_0=1),\qquad p_d=\Pr_n(X_0=X_d=1),\quad 1\le d\le R.
$$

Define the pair discrepancy
$$
J_H=\sum_{d=1}^R\frac{(p_d-\rho^2)^2}{p_d+\rho^2}.
$$

In particular $p_1=0$, so $J_H\ge\rho^2$. These are rational numbers in a finite model. Exact calculation at large heights may be costly. The denominator makes each summand comparable, within a factor two, to $(\sqrt{p_d}-\rho)^2$.

Let $D$ be total variation from the specified independent field of mean $2\Delta_H$ per site, with $\Delta_H=p_H-Hh$ as in [boundary.md](boundary.md). Let $D_*$ be the infimum of the distance over **all** products of Poisson counts with deterministic means, including unequal means.

For $H\to\infty$ and $N\ge100H$, the proposed criterion is
$$
D\to0\quad\Longleftrightarrow\quad D_*\to0
\quad\Longleftrightarrow\quad N J_H\to0.
\tag{1}
$$

Also $N J_H\to\infty$ implies $D_*\to1$. Consequently the original sufficiency assertion for every width sequence is equivalent to
$$
\sup_{\text{large even } H}\,
\sum_{d=1}^{40H}\frac{(g_d-1)^2}{g_d+1}<\infty,\qquad
g_d=p_d/\rho^2. \tag{2}
$$

If this sum diverges along any subsequence then choosing $N$ near $1/(\rho\sqrt{J_H})$ there, rounded to an even width, gives $N\Delta_H^2\to0$ and $D_*\to1$. One may take $N=256H$ off the subsequence to disprove convergence to zero. A growing single $g_d$, or suppression bounded away from one for a growing number of separations, would suffice. Bounds on two fixed zigzag shapes alone cannot decide (2).

A separate [likelihood calculation](pair-distance.md) proposes a formula for the actual distance in the intermediate regime. The criterion below has its own argument.

## 1. Size and locality estimates

All big-O constants below are independent of the width and of the specified events. Put $r=4^{-H}$, $a=3/4$, and $b=Hr$. From the [spatial estimate](spatial.md), $\rho=2\Delta_H(1+O(b))$ and $\rho\le4r$. We need a lower bound stronger than $16^{-H}$ to dispose of triples. The [rate estimate](rate.md) gives $\rho\ge(1/10)^H$ eventually. In particular $H^k r^2=o(\rho)$ for every fixed $k$. The probability of any omitted loop is at most $8HN2^{-12H}=o(N\rho^2)$. Thus we may work with $X$ throughout any regime with $N\rho^2=O(1)$.

Here is an alternative direct lower bound on $\rho$. There are $(n/2)\binom{H}{H/2}$ shortest simple cycles by the [rooting count](winding.md). In deleting such a cycle in order, each current vertex after the first and before the last two has two remaining neighbors, its successor and one spoke endpoint outside. After deleting the current vertex, each of those neighbors has degree two. Indeed the cycle has no chords and each outside contact is unique, since every cycle vertex uses its vertical edge and each row has two consecutive occupied sites. A degree-two neighbor has vacancy at most $3/5$ since after its deletion its two neighbors have vacancy at least $1/3$. Each of those deletion factors is therefore at least $5/11$, and the three exceptional factors are at least $1/4$. Summing twice the squared products gives $\rho\ge c[2(5/11)^4]^H/(H+1)$ for a constant $c>0$. The base $2(5/11)^4>1/16$ suffices for the same little-o estimates, including $2^{-12H}=o(\rho^2/H)$.

A label is a specified geometric short cycle. In every graph obtained by deleting vertices, the probability of a label $C$ present is $p_G(C)=2[Z(G-C)/Z(G)]^2$. For $k$ disjoint labels the probability is $2^k$ times the analogous squared ratio for their union. Impossible labels have probability zero. All such probabilities factor into products of at most $12kH$ squared vacancy ratios, times $2^k$.

The [ordinary log locality estimate](boundary.md) makes the following comparisons multiplicative. If a specified union of labels and its radius-$s$ neighborhood agree in two graphs, the log probability difference is at most $24kH(\log4)a^s$. One may also condition on arbitrary positive-probability evidence involving only edges with both endpoints outside that neighborhood, allowing one step of slack in $s$. Fix those edges in each matching first. Delete endpoints of occupied edges and also remove all exterior edges fixed to be vacant. The remaining matchings are uniform on graphs which may differ between the two colours. The same bound holds because the probability of the specified union is then $2^k$ times the product of the two deletion ratios. Averaging over the exterior evidence preserves both bounds.

In particular, for $N\ge256H$ the short single and pair probabilities at distances through $R$ agree with the reference ones up to factors $1+O(r)$. All relevant lifts are the same, inside at most $52H+1$ consecutive columns, with room for radius $26H$ on each side. This applies also to vanishing pair probabilities, which vanish at both widths. Translation by one column and one row preserves the marginal law, and stationarity gives equal joint probabilities for either sign of $d$.

In any vertex-deleted graph, the sum of occurrence probabilities over labels anchored in an interval of $L$ consecutive columns is at most $4(L+12H)r$. All such cycles lie in the enlarged interval with $L+12H$ columns. Sum the [rooted cycle tail](spatial.md) $8r$ over the vertices there and divide by $2H$ for each disjoint realized cycle. Thus the sum is $O(b)$ when $L=O(H)$, including a single anchor. Expose $k$ distinct short marks one at a time by summing over actual disjoint labels, then deleting the preceding ones. At the reference and target widths $N\ge256H$, for fixed $k\ge1$,
$$
\Pr(X_{i_1}=\cdots=X_{i_k}=1)\le C_k\rho b^{k-1}. \tag{3}
$$
In particular $J_H=O(H\rho b)$, since each summand is at most $p_d+\rho^2$. Widths $100H\le N<256H$ therefore have $N J_H\to0$ and $D\to0$ by the spatial upper bound. We work at $N\ge256H$ from here on.

## 2. Uniform conditioning on missing marks

For any vertex-deleted graph $G$, any short label $C$ and any family $F$ of **other** short labels, write $\bar F$ for the event that none occurs. Then
$$
\Pr_G(C\mid\bar F)=p_G(C)(1+O(b)). \tag{4}
$$
The event conditioned on is possible by the empty matchings. This estimate is uniform even when $F$ extends over a very long region and avoidance has very small probability.

Split $F$ into the labels $B$ within circular anchor distance $R$ of $C$ and the remaining $A$. The latter depend only on exterior edges at distance at least $28H$ from $C$. The locality comparison above gives $\Pr_G(C\mid\bar A)=p_G(C)(1+O(r))$, since $H a^{26H}=o(r)$.

First prove the upper bound $2p_G(C)$ by induction on $|F|$, simultaneously over all graphs. If $B$ is empty, locality suffices. Otherwise the induction hypothesis for $A$ bounds the probability that some label of $B$ occurs given $\bar A$ by at most $2\sum_{D\in B}p_G(D)=O(b)$. Dividing the locality upper bound by $1-O(b)$ proves the induction, in fact with factor $1+O(b)$. For the lower bound condition further on $C$ being present. The residual graph is $G-C$ with two independent matchings before imposing $\bar A$, and all labels intersecting $C$ except $C$ itself are impossible. Apply the just-proved upper bound on the residual graph to see that some label of $B$ occurs given $C,\bar A$ with probability $O(b)$. This proves (4). More generally, for a fixed pair of disjoint labels disjoint as labels from $F$, apply (4) successively in $G$ and $G-C$. The joint conditional probability differs by a factor $1+O(b)$ from its unconditional value.

## 3. The upper bound

Reveal the short indicators in column order, using circular distance for neighborhoods throughout. Let $q_i$ denote the conditional probability that $X_i=1$ given any possible revealed history.

- If there is no revealed positive mark within $R$ of $i$, then $q_i=\rho(1+O(b))$.
- If there is one such mark $j$, and no other revealed positive mark within $2R$ of $i$, then $q_i=(p_d/\rho)(1+O(b))$ with $d$ the circular distance from $i$ to $j$.
- For every history, $q_i=O(b)$.

To see the first and last assertions, specify the actual labels for the positive marks in the history. Delete their vertices. Absences are prohibitions on other labels. Apply (4) on the remaining graph to each label at $i$ and sum. For remote deletions use locality, and otherwise use the general $O(b)$ sum from §1. Each assertion survives averaging over the revealed positive labels. For the second assertion, first condition on the history **except** $X_j$. Every remaining positive mark has distance greater than $R$ from both $i$ and $j$. The same reasoning gives a marginal $\rho(1+O(b))$ at $j$ and joint probability $p_d(1+O(b))$ at $i,j$, by the two-label version of (4). Divide to condition on $X_j=1$. The argument uses uniqueness at a short mark when summing over labels.

Use squared Hellinger distance $h^2(P,Q)=\sum_x(\sqrt{P(x)}-\sqrt{Q(x)})^2$. For $q,\rho\le1/2$, the squared distance between the two Bernoulli laws is at most $2(\sqrt q-\sqrt\rho)^2$ by rationalizing the zero probabilities. The expected conditional squared distance to Bernoulli$(\rho)$ per column is at most
$$
O\left(\rho b^2+\sum_{d=1}^R\left[(\sqrt{p_d}-\rho)^2+b^2p_d\right]
+H^2\rho b^2\right)
=O(J_H)+o(\rho^2). \tag{5}
$$
Indeed the first case gives $O(\rho b^2)$. For each possible $j$ in the second case its history event has probability at most $O(\rho)$. A relative $O(b)$ error on $p_d/\rho$ contributes $O(b^2 p_d)$ after squaring and averaging. There are at most two indices per distance. The remaining histories have at least two past positive marks within $2R$, with probability $O(H^2\rho b)$ by (3), and squared distance $O(b)$. The last equality uses (3) and $H^k r^2=o(\rho)$ for every fixed $k$.

For clarity, the sum of these expectations bounds the **square** of total variation up to a constant. Here is a finite proof to handle histories with very small probabilities. Write $P$ for the true law and $Q$ for the independent Bernoulli law. Construct $Q'$ by using the $Q$ conditionals until a prefix first has likelihood ratio $Q/P\ge2$ (including a zero $P$ prefix reached under $Q$), then using the $P$ conditionals if defined, with arbitrary continuation otherwise. Telescoping the affinities $\sum\sqrt{P Q'}$ over prefix lengths gives
$$
h^2(P,Q')=\sum_i\sum_{\text{prefix }s\text{ before }i}
\sqrt{P(s)Q'(s)}\,h^2(P_i(\cdot\mid s),Q'_i(\cdot\mid s)).
$$
Zero-weight prefixes contribute zero. After stopping the conditional distance vanishes on the common support. Before stopping the weight is at most $\sqrt2 P(s)$. For the stopping event $A$, $P(A)\le Q'(A)/2$ by summing over first stopped prefixes. Since $Q$ and $Q'$ agree before stopping and $Q(A)=Q'(A)$,
$$
d_{\rm TV}(P,Q)\le d_{\rm TV}(P,Q')+Q'(A)
\le3 d_{\rm TV}(P,Q')\le3h(P,Q').
$$
Thus $N J_H\to0$ suffices for the Bernoulli approximation. Independent Poisson counts of mean $\rho$ instead cost $O(N\rho^2)$ in total variation, by coupling the indicators of nonzero counts and accounting for multiplicities. Replacing $\rho$ by $2\Delta_H$ costs $o(1)$ because the squared Hellinger distance of the products is
$$
2-2\exp\left[-N(\sqrt\rho-\sqrt{2\Delta_H})^2/2\right]
=O(N\rho b^2)=o(1).
$$
Finally add back the long cycles using §1.

## 4. Testing local pairs

We next show necessity, even against arbitrary deterministic means. First we record variance bounds for the short process. For real coefficients $u_i$ and $|w_d|\le1$, and any subset $I$ of the oriented pairs $(i,d)$ with $1\le d\le R$, the bounds are
$$
\begin{aligned}
\operatorname{Var}\left(\sum_i u_i X_i\right)&\le C\rho\sum_i u_i^2,\\
\operatorname{Var}\left(\sum_{(i,d)\in I} w_d X_i X_{i+d}\right)
&\le C N\sum_{d=1}^R w_d^2 p_d+o(N\rho^2).
\end{aligned} \tag{6}
$$
All column indices are cyclic. The restriction $R<N/2$ makes every unordered pair appear at most once.

For the first inequality, each diagonal variance is at most $C\rho$. For distances through $3R$ the absolute off-diagonal covariances sum to $O(H\rho b)$ per row by (3). At larger circular distance $s$ conditioning on the other indicator uses exterior evidence, so each covariance is at most $C\rho^2 H a^{s-12H-2}$ in absolute value. Sum the geometric series and use $2|u_i u_j|\le u_i^2+u_j^2$.

For the second inequality the diagonal sum is bounded by $CN\sum_d w_d^2p_d$. Two distinct pairs involve at least three sites. When their first columns are within $3R$, their absolute covariance is $O(\rho b^2)$ by (3) and the product of their means. There are $O(NH^3)$ such ordered pairs of pairs, costing $o(N\rho^2)$. At larger distance $s$ each pair event depends only on edges in an interval of at most $R+12H+1$ columns. The exterior comparison in §1, summing over disjoint labels, bounds the covariance by
$$
C(\rho b)^2 H a^{s-R-12H-2}.
$$
Summing over the two offsets, the first column and the circular distances costs $o(N\rho^2)$. This proves (6).

Consider a subsequence on which the distance to some product Poisson law with means $q_i\ge0$ stays bounded away from one. From the [exclusion lower bound](exclusion.md), $N\rho^2=O(1)$, since otherwise a further subsequence tends to infinity. We may therefore replace the true counts by $X$ with total variation error $o(1)$. Write $\rho_N=\Pr_N(X_0=1)$. We claim
$$
B:=\sum_i\frac{(q_i-\rho_N)^2}{q_i+\rho_N}=O(1). \tag{7}
$$
Take the linear statistic in (6) with $u_i=(q_i-\rho_N)/(q_i+\rho_N)$. Its mean gap is $B$, and the sum of its variances is at most $CB$ by (6), $\rho_N\sim\rho$, and independence under the product. An unbounded $B$ along a further subsequence would separate the laws by Chebyshev at the midpoint of the means, a contradiction.

Keep the indices $G=\{i:q_i\le2\rho\}$. By (7), at most $O(1/\rho)$ indices are discarded and $\sum_{i\in G}|q_i-\rho_N|\le C\sqrt{N\rho}$ by Cauchy–Schwarz. In (6) take all pairs with both ends in $G$, and
$$
w_d=\frac{p_d-\rho^2}{p_d+\rho^2}.
$$
Test this same quadratic statistic on the observed counts under both laws. Its mean under the short process minus its mean under the product is
$$
N J_H+o(1). \tag{8}
$$
Here are the errors in (8).

1. Replacing the actual joint probabilities by $p_d$ costs at most $O(N H r\rho b)=o(N\rho^2)$ by locality and (3).
2. Removing pairs incident to discarded sites from the nominal difference $N\sum_d w_d(p_d-\rho^2)$ costs at most $O(H b)=o(1)$ using $O(1/\rho)$ such sites and (3).
3. On retained pairs, replacing $q_i q_{i+d}$ by $\rho_N^2$ costs at most $O(H\rho\sqrt{N\rho})=o(1)$ by (7) and $N\rho^2=O(1)$. Changing $\rho_N^2$ to $\rho^2$ costs $O(NH r\rho^2)=o(1)$.

The sum of variances is $O(N J_H)+o(1)$. For the short process apply (6) and $\sum_d w_d^2 p_d\le J_H$. Under the product, disjoint pairs give zero covariance. Diagonal terms sum to $O(N\rho^2\sum_d w_d^2)=O(N J_H)$ since each retained mean is at most $2\rho$. Distinct pairs sharing an index cost $O(NH^2\rho^3)=o(1)$ by the second moment of a Poisson variable.

If $N J_H\to\infty$, (8) contradicts the subsequence assumption by a midpoint test. If $N J_H$ stays bounded below by a positive constant, the distance cannot tend to zero. In fact, for any statistic with mean gap $g$ and sum of variances $V$, total variation is at least $g^2/(2V+g^2)$ by centering at the midpoint and applying Cauchy–Schwarz with respect to the sum of the laws. Taking products approaching the infimum proves (1) and the divergence assertion.

## Applying the criterion

The [later wall and range argument](spatial-threshold.md) proposes $J_H/\rho_H^2\asymp\sqrt H$ and gives an explicit counterexample to the original sufficiency statement. The criterion by itself does not estimate the pair sum uniformly in height. It shows that there is no independent obstruction from higher clusters at the proposed scale. The two-point information needed is confined to distances through $40H$ on one finite torus with the short-loop cutoff. Every finite table can be checked by summing $4[Z(G-C-D)/Z(G)]^2$ over disjoint label pairs at the specified marks. No shape truncation is allowed in that identity except the stated length cutoff. The [contact replay](contact.md) includes proper cycles of every length, so it requires a tail adjustment for use here. Removing long proper cycles costs at most $8H2^{-12H}$ per specified start by the rooted tail, plus the full-projection probability if it was included. In a pair estimate multiply the single-anchor tail for each removed long loop by an upper bound for the marginal of the other proper loop, by deleting that other loop first. For a lower bound on the sum, a certified lower estimate $g_d\ge L_d>1$ contributes at least $(L_d-1)^2/(L_d+1)$. To detect suppression one instead needs an upper estimate $g_d\le U_d<1$, contributing at least $(1-U_d)^2/(1+U_d)$.
