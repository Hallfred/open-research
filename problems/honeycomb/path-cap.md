# Two disjoint paths and a Euclidean distance

**Candidate proof · 29 December 2026.** The path inequality below is finite. It uses only bipartiteness and nonnegative edge weights. See [the pair-rate argument](pair-rate.md) for the application to winding on the honeycomb lattice. No negative weight is used as a probability.

## Finite inequality

For a finite bipartite graph $G$ write $Z$ for its matching partition function with unit monomer weights. Subscripts denote deletion of vertices, so $Z_a=Z(G-a)$ and $Z_{ab}=Z(G-a-b)$. A simple path $P$ has edge product $w(P)$. Put
$$
 S_{ab}=\sum_{P:a\to b} w(P)Z(G-V(P))^2,\qquad
 C_{ab}=S_{ab}/Z^2.
$$
For four distinct vertices $a,b,c,d$, take $a,b$ on one bipartition class and $c,d$ on the other. Let $T$ sum
$$
 w(P)w(Q)Z(G-V(P)-V(Q))^2
$$
over vertex-disjoint paths $P,Q$ joining $a,b$ to $c,d$ in either pairing. The path starting at $a$ is first. Then
$$
 \boxed{\quad \left|\sqrt{S_{ac}S_{bd}}-\sqrt{S_{ad}S_{bc}}\right|\ \le Z\sqrt{T}\ \le\
   \sqrt{S_{ac}S_{bd}}+\sqrt{S_{ad}S_{bc}}.\quad}
 \tag{1}
$$
In particular $T/Z^2\le2(C_{ac}C_{bd}+C_{ad}C_{bc})$. The upper bound remains valid when only one pairing is retained. The lower bound needs the full sum.

For arbitrary real monomer weights the [Heilmann–Lieb path identity](literature.md) takes the bipartite form
$$
 S_{ij}=\epsilon_{ij}(Z Z_{ij}-Z_i Z_j),\qquad
 \epsilon_{ij}=
 \begin{cases}+1& i,j\text{ in opposite classes},\\-1&i,j\text{ in the same class}.\end{cases}
 \tag{2}
$$
Indeed compare two copies with missing sites $i,j$ in the same copy or different copies. Interchange layers along the alternating component meeting $j$ unless it also contains $i$. Equivalently expand $Z Z_{ij}-Z_i Z_j$ as a polynomial in all the weights. Unpaired contributions are simple paths from $i$ to $j$, with the endpoint constraints fixing the alternating colors. The remaining graph contributes its partition function squared. The sign is determined by the path-length parity. This proves (2) first at positive monomer weights, hence identically as a polynomial. For unit monomer weights $C_{ij}$ is the absolute monomer covariance.

Adjoin a vertex $v$ on the same side as $a,b$, with edges to $c,d$ of weights $t,u>0$. Give it monomer weight $z$ and use hats for the augmented partition functions. Then
$$
 \widehat Z(z)=z Z+t Z_c+u Z_d.
$$
Set $z_* = -(t Z_c+u Z_d)/Z$. At this real root (2) gives
$$
 \sum_{P:a\to b}w(P)\widehat Z_{V(P)}(z_*)^2
 =\widehat Z_a(z_*)\widehat Z_b(z_*).
$$
Every summand is nonnegative, including the ones avoiding $v$. A path through $v$ uses both new edges. Cutting them out gives precisely the two disjoint paths in $T$, with either order of $c,d$. The through contribution is therefore $tuT$. On the other hand
$$
 \widehat Z_a(z_*)=
 \frac{t(ZZ_{ac}-Z_a Z_c)+u(ZZ_{ad}-Z_a Z_d)}{Z}
 =\frac{t S_{ac}+u S_{ad}}{Z},
$$
and analogously for $b$. Thus
$$
 Z^2 T\le S_{ac}S_{bd}+S_{ad}S_{bc}
                 +(t/u)S_{ac}S_{bc}+(u/t)S_{ad}S_{bd}.
$$
Minimize over $t/u>0$, using an infimum if a factor vanishes, to obtain the upper half of (1). To see the other half, observe that the **avoiding** contribution remains nonnegative for all real $t,u$. The polynomial identity still holds, and every path avoiding $v$ uses only original edges. Thus
$$
 (tS_{ac}+uS_{ad})(tS_{bc}+uS_{bd})-tu Z^2T\ge0
 \quad\text{for all }t,u\in\mathbb R .
$$
Its discriminant is nonpositive, including the degenerate cases by continuity or direct inspection. This proves both sides of (1).

## A distance between targets

Keep the two sources $a,b$ fixed. For any target $c$ on the other side define a vector indexed by simple paths from $a$ to $b$ in the original graph,
$$
  f_c(P)=\sqrt{w(P)}
  \left(Z\,{\bf1}_{c\notin V(P)} Z(G-V(P)-c)-Z_c Z(G-V(P))\right).
$$
The same avoiding contribution multiplied by $Z^2$ is exactly $\|t f_c+u f_d\|^2$. Comparing the coefficients gives
$$
 \|f_c\|^2=S_{ac}S_{bc},\qquad
 2\langle f_c,f_d\rangle=S_{ac}S_{bd}+S_{ad}S_{bc}-Z^2T.
$$
Consequently on targets with $S_{ac}>0$,
$$
 \left\|\frac{f_c}{S_{ac}}-\frac{f_d}{S_{ad}}\right\|
  =\frac{Z\sqrt{T}}{\sqrt{S_{ac}S_{ad}}}.
$$
This is a Euclidean pseudometric simultaneously on every finite target set. Distinct targets can have distance zero if disjoint paths are impossible. The norms of the two vectors are $\sqrt{S_{bc}/S_{ac}}$ and $\sqrt{S_{bd}/S_{ad}}$. The ordinary and reverse triangle inequalities recover (1).

## A useful three-vertex version

In the original graph give a third vertex $v$ variable monomer weight. Evaluate (2) for $a,b$ at $z_*=1-Z/Z_v$. The value after deleting $a$ at this root is $(Z_a Z_v-Z Z_{av})/Z_v$, with magnitude $S_{av}/Z_v$, and similarly for $b$. Restricting the nonnegative square sum to paths through $v$ gives
$$
 \sum_{P:a\to b,\ v\in P}w(P)\frac{Z(G-V(P))^2}{Z^2}
 \le \frac{C_{av}C_{vb}}{R_v^2},\qquad R_v=Z_v/Z.
 \tag{3}
$$
Here the colors of the three vertices are arbitrary. In a unit-weight subcubic graph $R_v\ge1/4$. The upper bounds in (1) and (3) pass to the plane on finite collections of paths by local convergence of vacancy ratios, then on all simple paths by monotone exhaustion.

For the lower bound in (1) one must also exclude escape of pair mass. In any remaining unit-weight graph with degree at most three, start at a fixed vertex $i$. At vertex $j$ stop with probability $R_j$ or step to each neighbor $k$ with probability $R_j R_k(G-j)$ and delete $j$. Vacancy recursion normalizes these probabilities. A fully stopped path has probability equal to its squared deletion weight divided by $R_i$. Hence paths of at least $r$ edges from one start have total squared weight at most $(3/4)^r$. Factor each normalized pair summand by deleting the first path and then the second in the remaining graph. The second sum is at most one. Reverse the order for the tail of the second path. Thus in both pairings together the mass with either path of at least $r$ edges is at most $4(3/4)^r$, uniformly in the finite box. This justifies passing the lower bound to the plane as well.

## Why a coefficient one on the two products fails

In a bipartite tree satisfying the endpoint assumptions let disjoint paths $L:a\to c$ and $R:b\to d$ be joined by one edge $xy$ with $x\in L,y\in R$. Put $X=Z(L)Z(R)$ and $Y=Z(L-x)Z(R-y)$ at unit activities. Then $T=1$, $Z=X+Y$, $S_{ac}S_{bd}=X^2$ and $S_{ad}S_{bc}=Y^2$. This gives equality in (1), and the mixed term cannot be discarded.

The failure also occurs on an ordinary open honeycomb slab with columns $0,\ldots,3$, rows $1,\ldots,4$, and upward edges at even $x+y$. Choose the sites in columns 0 and 2 on both bottom and top. Direct enumeration gives
$$
 Z=2679,\quad T=1,\quad
 (S_{ac},S_{bd},S_{ad},S_{bc})=(1718,1989,1479,1479).
$$
Therefore $Z^2T=7,177,041$ exceeds $5,604,543$, the sum of the two products.

Run `python3 problems/honeycomb/verification/test_path_cap.py` to reproduce this gap. The script enumerates simple paths and disjoint pairs directly, computes residual counts by vertex deletion, and evaluates the negative-root identity and both vector coefficients with rational arithmetic. It checks all sixteen subgraphs of a four-vertex complete bipartite graph, the equality tree, one hundred weighted bipartite examples and twenty-one choices of slab and endpoints.
