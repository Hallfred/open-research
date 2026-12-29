# An exponentially decaying wall field for disjoint paths

**Candidate lemma · 29 December 2026.** This transfers a hard spatial constraint on a pair of paths with ordinary plane weights to a slightly relaxed hard constraint on the single paths in the square-root inequality. It avoids estimating either path in the matching law of a half-plane with a free side.

Write $x(v)$ for the horizontal coordinate, fix an integer $B\ge1$ and let
$$
 f(v)=\min\{1,(32/33)^{x(v)+B}\},\qquad a_s(v)=\exp(sf(v)),\qquad 0\le s\le\log 2 .
$$
All edge weights are one. On the plane or a finite box use these monomer weights and write
$$
 w_s(S)=\left[Z_s(G-S)/Z_s(G)\right]^2,\qquad W(S)=\sum_{v\in S} f(v).
$$
For a finite union $S$ of $k$ vertex-disjoint simple paths, including isolated vertices as paths if desired, one has
$$
 \exp[-8sW(S)]\,w_0(S)\le w_s(S)
 \le \exp\left[\frac{88}{29}ks-\frac{7}{58}sW(S)\right]w_0(S).
 \tag{1}
$$
For the upper bound in a finite box assume that every vertex in the exterior of $S$ adjacent to $S$ has degree three in $G$. This is automatic in the plane. The lower bound does not require this extra degree assumption.

## 1. What deleting a site costs

For a finite vertex-deleted graph $F$, let $D_s(F)$ denote the expected sum of $f$ over its monomers. For every site $u$ of $F$,
$$
 |D_s(F)-D_s(F-u)|\le \frac{32}{29} f(u).
 \tag{2}
$$
Indeed, sample the status of $u$ in a matching on $F$. If it is free, the residual matching is the desired sample on $F-u$, and the only monomer discrepancy is $u$. If it uses edge $uv$, couple the matchings on $F-u$ and $F-u-v$ by repeating the same rule at $v$ with the roles exchanged. The recursive marginal on $F-u$ is its ordinary matching law for every choice of $v$, hence also after averaging. Only the final stopping site contributes a difference in the weighted monomer count, with sign depending on the parity of the path.

In any residual graph the chance of stopping is at least $1/4$, since the monomer weight is at least one and the at most three neighboring vacancy ratios are at most one. If $L$ is the number of steps then $\Pr(L\ge j)\le(3/4)^j$. Neighboring values of $f$ differ by a factor at most $33/32$. Hence the expected terminal weight divided by $f(u)$ is at most
$$
 \mathbb E(33/32)^L
 \le \frac{1-3/4}{1-(3/4)(33/32)}=\frac{32}{29}.
$$
This proves (2) uniformly over all previous deletions. A succession of such deletions gives the corresponding sum bound for any finite set.

For an algebraic cross-check write $D(u;F)=-\partial_s\log R_F(u)$ with $R_F(u)=Z_s(F-u)/Z_s(F)$, $p=a_s(u)R_F(u)$, $p_{uv}=R_F(u)R_{F-u}(v)$. Differentiating the exact vacancy recursion gives
$$
 D(u;F)=p f(u)-\sum_{v\sim u}p_{uv}D(v;F-u).
$$
As $p\ge1/4$ and $\sum_v p_{uv}=1-p$, induction bounds the absolute value divided by $f(u)$ by $p+(1-p)(33/32)(32/29)\le32/29$. This gives (2) directly.

## 2. Comparing a path set with the original graph

In the full $s$-weighted matching law, expose all edges incident to $S$. Let $J$ be the outside vertices matched to $S$. The remaining matching on $G-S-J$ has its ordinary weighted law. Write $\mu_v$ for the probability that $v$ is a monomer in the full graph and put $A=\sum_{v\in S} f(v)\mu_v$. Then
$$
 \Delta=D_s(G)-D_s(G-S)
 =A+\mathbb E[D_s(G-S-J)-D_s(G-S)].
$$
Equation (2) bounds the absolute value of the second term by
$$
 \frac{32}{29}\sum_{v\in S,\ u\notin S,\ u\sim v}
 f(u)\Pr(vu\text{ occupied})
 \le\frac{33}{29}\sum_{v\in S}f(v)
 \sum_{u\sim v,\ u\notin S}\Pr(vu\text{ occupied}).
 \tag{3}
$$
In particular $|\Delta|\le(1+33/29)W(S)\le4W(S)$ without any further assumption.

For the lower bound on $\Delta$, use the full-degree condition on exterior neighbors. With $R_F(v)=Z_s(F-v)/Z_s(F)$, each edge to an exterior neighbor satisfies
$$
 \frac{\Pr(vu\text{ occupied})}{\mu_v}=\frac{R_{G-v}(u)}{a_s(v)}
 \le \frac23 .
$$
After deleting $v$, the vertex $u$ has two remaining neighbors. In the vacancy recursion for $u$, each of those neighbors has ratio at least $1/(2+2)=1/4$ since its monomer weight is at most two and it has at most two remaining neighbors after deleting $u$. This proves the displayed edge bound. Notice that $\mu_v=a_s(v)R_G(v)\ge1/4$.

An interior path site has at most one outgoing edge from $S$. The total excess over one, counted only where positive, is at most $2k$ by the endpoint degrees. Therefore (3) is at most $(22/29)(A+2k)$, and
$$
 \Delta\ge\frac7{29}A-\frac{44}{29}k
 \ge\frac7{116} W(S)-\frac{44}{29}k .
$$
Finally $\partial_s\log w_s(S)=-2\Delta$. Integration proves (1). The plane statement follows by exhaustion for each finite $S$. The vacancy recursion has the same uniform log contraction bound $3/4$ since the monomer weights are at least one. In particular the interior ratios converge independently of the far boundary.

## 3. Pair comparison with a logarithmic displacement of the wall

For any two distinct sites $i,j$ with horizontal coordinates nonnegative, put
$$
 C_{ij}=\sum_{P:i\to j}w_0(V(P)),\qquad
 C_{ij}^{+}(2B)=\sum_{\substack{P:i\to j\\\min x(P)\ge-2B}} w_0(V(P)).
$$
These are ordinary plane weights. With $s=\log 2$ and $B=\lceil200\log H\rceil$ for $H\ge2$, define
$$
 A_{ij}=C_{ij}^{+}(2B)+H^{-16}C_{ij}.
$$
Then for any four distinct sites $a,b,c,d$ in $x\ge0$ with $a,b$ on one bipartition class and $c,d$ on the other, the sum $T^+$ of the ordinary squared plane deletion weights of disjoint paths from $a,b$ to $c,d$ in either pairing, both contained in $x\ge0$ and together using at most $24H$ sites, satisfies
$$
 T^+\le
 2^{176/29}\exp\big(192(\log 2)H(32/33)^B\big)
 \left(\sqrt{A_{ac} A_{bd}}+\sqrt{A_{ad} A_{bc}}\right)^2 .
 \tag{4}
$$
The prefactor is bounded independently of $H$. Indeed on the specified pairs $W(S)\le24H(32/33)^B$, so (1) allows replacement of their ordinary weights by the tilted ones at the indicated exponential cost. Enlarge to all tilted disjoint paths and apply the [negative-root cap](path-cap.md) in finite boxes, with positive monomer activities $a_s$ on the original vertices. The cap proof works for any fixed positive monomer weights on the original vertices. Its linear expansion in the artificial weight and the bipartite signed path identity are unchanged. The identity uses **squared deletion ratios** directly. At nonunit monomer weights these differ from absolute monomer covariances by endpoint activities. No endpoint factors are needed when the path sums themselves are used throughout.

For the one-path sums in this step one must take care with the finite box boundary in (1). First pass to the plane with $H,B$ fixed. The normalized one-path sums in each finite box equal absolute monomer covariance divided by the endpoint monomer weights, by the bipartite polynomial identity. They converge to the sums of the plane weights of all paths. To see this last equality directly, the probability of any particular stopped path from $i$ to $j$ is
$$
 a_s(j)w_s(V(P))/R_G(i)
$$
by multiplying the recursive transition probabilities. The probability of surviving $l$ steps is at most $(3/4)^l$, uniformly in the box. The tails therefore vanish uniformly and the sums converge. On the left of the inequality it is enough to keep the original finite, length-restricted family of paths as the boxes grow.

For a single path visiting a column smaller than $-2B$, at least $B$ of its sites have $f=1$ by nearest-neighbor steps and its initial position. The weight loss in (1) is at least the factor $\exp[-(7/58)(\log 2) B]\le H^{-16}$ apart from the common constant $2^{88/29}$. All remaining paths have weight at most $2^{88/29}$ times their ordinary weight. This proves (4). Replacing $x(v)$ throughout by $x(v)-x_{\rm wall}$ gives the same conclusion at any integer wall.

The only remaining wall estimates in (4) concern ordinary single paths. In particular a free boundary is never introduced into their matching environment.
