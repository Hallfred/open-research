# The full asymptotic distance from independent positions

**Candidate strengthening of the [pair criterion](pair-criterion.md) · 29 December 2026.** Keep its notation, including $R=40H$, reference width $256H$, short-cycle marginal $\rho$, two-point probabilities $p_d$, $b=H4^{-H}$, $r=4^{-H}$, distances $D,D_*$ and $J_H$. The argument uses the conditioning estimates there and gives a second way to obtain (1) of that note.

## Claim

Let $\Pi_P$ and $\Pi_Q$ denote products of $R+1$ independent Poisson laws with respective mean vectors
$$
(0,N p_1,\ldots,N p_R),\qquad
(N\rho^2/2,N\rho^2,\ldots,N\rho^2).
$$
The first coordinate counts sites with multiple marks. The others count unordered pairs at each short separation. We propose that for even $H\to\infty$ and even $N\ge100H$,
$$
D=d_{\rm TV}(\Pi_P,\Pi_Q)+o(1),\qquad
D_*=d_{\rm TV}(\Pi_P,\Pi_Q)+o(1). \tag{1}
$$

Thus the homogeneous pressure prediction achieves the optimal distance up to vanishing absolute error, even if the distance stays strictly between zero and one. This describes the distance by a finite set of pair parameters without presuming a limit for those parameters.

For example, if $N\Delta_H^2\to t<\infty$, the zeroth coordinate and $p_1=0$ give a distance at least $1-e^{-6t}+o(1)$. The other coordinates can increase it. The affinity of the two product laws is exactly
$$
\exp\left[-\frac{N}{2}\left(\rho^2/2+\sum_{d=1}^R(\sqrt{p_d}-\rho)^2\right)\right].
$$
Indeed the single-coordinate affinity follows by summing the exponential series. Since one minus affinity is at most total variation and total variation is at most the square root of one minus affinity squared, (1) implies the pair criterion.

The [spatial upper bound](spatial.md) disposes of widths below $256H$, where also $NJ_H=o(1)$ by the crude estimate in §1 of the pair criterion. The [exclusion lower bound](exclusion.md) handles $N\rho^2\to\infty$, when the first coordinate alone forces the right side to tend to one. It suffices by subsequences to treat $N\ge256H$ and $N\rho^2=O(1)$ throughout the rest of this note. Then $N H^k\rho b^2=o(1)$ for any fixed $k$. We may omit long loops at total variation cost $o(1)$.

## 1. An elementary rare-event estimate

For finitely many indicators $Y_a$ of means $\pi_a$ choose any order. For each $a$ classify its preceding indices into near indices $B_a$ and remote indices, whose indicators generate $\mathcal F_a$. The distance between the joint law of all the indicators and the independent Poisson vector of means $\pi_a$ is bounded by
$$
\sum_a\left[
\pi_a^2+
\mathbb E|\mathbb E(Y_a\mid\mathcal F_a)-\pi_a|
+2\sum_{c\in B_a}(\mathbb E Y_aY_c+\pi_a\pi_c)\right]. \tag{2}
$$
Indeed, compare sequentially to independent Bernoulli variables by replacing the last conditional first and moving backwards. This costs the sum over $a$ of the mean absolute deviations of the full conditional probabilities from $\pi_a$. On the event that any near predecessor is one, the contribution for index $a$ is at most $\sum_{c\in B_a}(\mathbb E Y_aY_c+\pi_a\pi_c)$. On its complement all near bits are fixed to zero. Condition on the remote history, expand the signed deviation restricted to that complement as the full signed deviation minus its restriction to a near hit, and take absolute values. This costs the remote error plus the same sum once more. Finally the Bernoulli and Poisson variables of the same mean differ by at most $\pi_a^2$ in total variation.

For observed integer counts $x$, and a fixed set $G$ of retained columns, use the indicators
$$
Y_{i,0}=1_{\{x_i\ge2\}},\qquad
Y_{i,d}=1_{\{x_i>0,\ x_{i+d}>0\}},\quad 1\le d\le R,
$$
retaining only indicators whose indices all lie in $G$. Sum over $i$ at each $d$ to form a vector $C_G$. Write $C$ for all columns. The following statements hold uniformly over $G$ with at most $O(1/\rho)$ omitted sites.

**Under the true law, $C_G$ is within $o(1)$ of $\Pi_P$.** Work with the short indicators $X$. Multiplicities then vanish. Use (2) for the pair indicators, taking preceding pairs whose first columns have circular distance at most $3R$ as near. There are $O(N H)$ indices and $O(N H^3)$ near pairs of indices. Their individual probabilities are $O(\rho b)$ and two distinct indicators involve at least three sites, so their joint probabilities are $O(\rho b^2)$ by (3) of the pair criterion. The first and last sums in (2) are $o(1)$. Remote evidence has relative effect $O(r)$ by the exterior comparison in §1 there, since the supporting intervals have length at most $R+12H+1$. Its cost is $O(N H r\rho b)=o(1)$. Summing the resulting independent Poisson variables over the first index leaves independent coordinates. The sum of the absolute errors of their means relative to $N p_d$ is $O(N H r\rho b+H b)=o(1)$ by locality and the bound on omitted sites. Independent Poisson vectors at these two sets of means differ in total variation by at most that sum, by adding independent Poisson increments to couple each coordinate.

**Under independent counts, a corresponding estimate holds.** Write $s_i=\Pr(x_i>0)$ on $G$. Suppose $s_i=O(\rho)$ and $\Pr(x_i\ge2)=O(\rho^2)$ there. All the means are $O(\rho^2)$, distinct near indicators have joint probabilities $O(\rho^3)$, and remote indicators are independent of the current one. Thus (2) again costs $o(1)$ for the same neighborhoods. In particular for independent Bernoulli$(\rho)$ counts and all sites retained, the coordinates $1,\ldots,R$ agree in total variation up to $o(1)$ with the corresponding marginal of $\Pi_Q$.

## 2. Why nonuniform means cannot improve the distance

Consider any product of Poisson laws staying a fixed distance below one in total variation from the true process, along a subsequence. Otherwise the lower bound in (1) holds automatically. Use (7) and the retained set $G$ of §4 of the pair criterion, with means $q_i\le2\rho$ there. We have
$$
\#G^c=O(1/\rho),\qquad
\sum_{i\in G}|q_i-\rho|=O(\sqrt{N\rho}+N\rho r).
$$
Under that product the estimate for independent counts applies. The zeroth-coordinate mean is $\sum_{i\in G}(q_i^2/2+O(\rho^3))$, and each other coordinate has mean $\sum_{i,i+d\in G}(q_i q_{i+d}+O(\rho^3))$. Their summed absolute error from the means of $\Pi_Q$ is at most
$$
O\left(H[\rho+\rho\sqrt{N\rho}+N\rho^2r+N\rho^3]\right)=o(1).
$$
Consequently $C_G$ has law within $o(1)$ of $\Pi_Q$ under this product, and within $o(1)$ of $\Pi_P$ under the true process. Total variation cannot increase on observing only $C_G$, so $D_*\ge d_{\rm TV}(\Pi_P,\Pi_Q)-o(1)$ by taking products approaching the infimum.

## 3. Replacing the true history by its one-neighbor conditional

For the upper bound it suffices to use products of Poisson counts of mean $\rho$, which are within $o(1)$ of the specified pressure products by the last paragraph of §3 of the pair criterion. Define an auxiliary binary law $P'$ sequentially in column order with the following conditional probabilities.

- If exactly one preceding occupied site lies within circular distance $R$ of $i$, use $p_d/\rho$, where $d$ is that distance.
- In every other case use $\rho$.

These are probabilities, in fact $O(b)$ by (3) of the criterion. The law $P'$ is within $o(1)$ in total variation of the short process. To check this, apply the three history estimates of §3 there. With no preceding hit in range, the conditional squared Hellinger distance to $P'$ is $O(\rho b^2)$. With one such hit and no other within $2R$, it is $O((p_d/\rho)b^2)$, including zero when $p_d=0$. Each candidate hit has probability $O(\rho)$. In all remaining histories it is $O(b)$, and the probability of at least two preceding hits within $2R$ is $O(H^2\rho b)$. Summed over columns these expected squared distances are
$$
O\left(N[\rho b^2+b^2\sum_{d=1}^R p_d+H^2\rho b^2]\right)=o(1).
$$
The stopped-affinity argument from §3 of the pair criterion gives the claimed replacement.

## 4. Only the pair likelihood remains

Let $Q$ be the independent Bernoulli$(\rho)$ law, and $L=dP'/dQ$. Write $U_i$ for the preceding indices within circular distance $R$, $d(i,j)$ for that distance, $g_d=p_d/\rho^2$, and
$$
c_d=\log\frac{1-\rho g_d}{1-\rho}
=\rho-\rho g_d+O(b^2).
$$
We claim under $Q$, outside a set of probability $o(1)$,
$$
L=\left(\prod_{d=1}^R g_d^{C_d}\right)
\exp\left[-N\sum_{d=1}^R(p_d-\rho^2)+o_Q(1)\right], \tag{3}
$$
where $C_d$ is the $d$th coordinate of $C$ and $0^0=1$. The error tends to zero in $Q$-probability. No logarithm of $g_d$ is needed.

Indeed, the probability that some occupied site has two or more occupied predecessors in range is at most $O(NH^2\rho^3)=o(1)$. Off this event, all conditional factors at occupied sites give exactly the product in (3), since each close unordered pair occurs once. The log factors at empty sites with exactly one occupied predecessor have sum differing from
$$
S=\sum_i\sum_{j\in U_i} x_j c_{d(i,j)}
$$
by $o_Q(1)$. Terms in $S$ with occupied $i$ have expected total absolute weight $O(NH\rho^2 b)$. Terms at sites with at least two occupied predecessors cost $O(NH^2\rho^2 b)$ using $m\,1_{\{m\ge2\}}\le m(m-1)$ for the predecessor count. Both bounds vanish. Each distance occurs $N$ times in the double sum. Thus
$$
\mathbb E_Q S=N\rho\sum_{d=1}^R c_d
=-N\sum_{d=1}^R(p_d-\rho^2)+O(NH\rho b^2).
$$
Regrouping by $j$, each coefficient of $x_j$ has magnitude $O(H b)$. Independence gives $\operatorname{Var}_Q S=O(N\rho H^2 b^2)=o(1)$, proving (3).

Finally an independent Poisson product of mean $\rho$ assigns mass
$$
c=[e^{-\rho}(1+\rho)]^N=\exp(-N\rho^2/2)+o(1)
$$
to binary configurations. Conditional on this event the law is independent Bernoulli$(\rho/(1+\rho))$, within $o(1)$ of $Q$ because the squared Hellinger distance is $O(N\rho^3)$. The common mass of $P'$ and the Poisson product is therefore $\mathbb E_Q\min(L,c)+o(1)$. In this expression the residual exponential in (3) can be removed at cost $o(1)$. For every $z\ge0$ and $0\le c\le1$, multiplying $z$ by $e^u$ changes $\min(z,c)$ by at most $\min(1,e^{|u|}-1)$. This remains valid for zero factors and unbounded $g_d$.

By §1 we can replace the vector of $C_d$ for $d\ge1$ under $Q$ by independent Poisson counts of means $N\rho^2$ in this bounded expectation. The expression in (3) without its residual is exactly the likelihood ratio of the positive-distance coordinates of $\Pi_P$ to those of $\Pi_Q$. The probability of a zero zeroth coordinate under $\Pi_Q$ is $\exp(-N\rho^2/2)$, while $\Pi_P$ requires it. Hence the expectation is the common mass of $\Pi_P$ and $\Pi_Q$ up to $o(1)$. Taking one minus common mass yields the upper bound in (1).

This calculation identifies the leading statistical experiment for separating the two laws in total variation. It does not by itself characterize all other spatial observables or decide how the pair discrepancies grow with height.


## 5. Small checks and scope

Run `python3 problems/honeycomb/verification/test_pair_distance.py`. The first test enumerates binary strings with wraparound and a forbidden offset. It checks the likelihood identity before replacing the miss factors by their limit. A second test compares direct overlap with the clipped likelihood average. A third checks the normalizer for binary strings with adjacent hits forbidden.

In that last auxiliary model an independent Poisson field of mean $z$ per column conditioned on no conflicts has exact distance $1-e^{-Nz}(\lambda_+^N+\lambda_-^N)$ from the original field, by [exclusion.md](exclusion.md). When $z=c/\sqrt N$ the limit is $1-e^{-3c^2/2}$. This checks the relative factors for repeated and neighboring hits. The finite checks exercise the probability argument. They do not prove a limit for the physical pair profile.
