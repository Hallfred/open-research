# A local upper bound from horizontal run reversals

Candidate argument, 29 December 2026. Use the plane path identity and open-path weight bound of the [bridge argument](bridges.md), and the entire-row estimate $L_n\asymp\tau^n$ in [the slab estimate](slab-load.md). The [Gaussian estimate](row-tail.md) is not needed for the upper bound.

For any start $a$ on row zero, $n\ge1$ and any integer $x$, the proposed estimate is
$$
C_{a,(x,n)}\le C\,\tau^n/\sqrt n .\tag{1}
$$
Here $C_{ab}=|\operatorname{Cov}(M_a,M_b)|$. Sum over all ordered simple paths from $a$ to row $n$ with unrestricted terminal column, with squared plane deletion weights $w(P)$. Their total mass is at most $C\tau^n$ by the row result and its neighbor comparison. These are paths in the **full plane**, permitted to visit the target row before terminating, or to leave the slab.

## Many reversible horizontal runs

Let $V$ count vertical edges. Paths with more than $10n$ vertices have total weight at most $q^{10n}$ by survival, $q=3/4$. Paths with $V>11n/6$ have total weight $O(\beta^n)$ for $\beta=0.295^{11/6}<0.1108<\tau$. Indeed $w(P)\le C_0 B^{|P|}$ with $B=0.3172$ and $|P|$ counting vertices. Each of the $V-1$ intervening horizontal runs is monotone of positive length. The two end runs allow zero length. At each vertex the only possible vertical direction is forced. Dropping all constraints except these run conditions bounds the mass at $V\ge1$ by
$$
C_0 B^2\left(1+2\sum_{r\ge1}B^r\right)^2
       \left(\frac{2B^2}{1-B}\right)^{V-1}.
$$
The geometric factor is less than $0.295$. Both discarded errors are $o(\tau^n/\sqrt n)$.

For each remaining path let $u$ count the boundaries between rows $j$ and $j+1$ for $0\le j<n$ crossed exactly once. All other such boundaries are crossed at least three times since their net crossing is one. Thus $3n-2u\le V$, so $u\ge7n/12$. There are at least $2u-n-1\ge n/6-1$ interior rows $r$ with single boundaries immediately above and below. The whole intersection with such a row is one monotone run. Indeed, the path starts below it, enters through the lower boundary, leaves through the upper one, and cannot cross either again. Its horizontal length $\ell$ is positive and odd by vertical-edge parity.

Take $K=1024$. Define the load at row $r$ by
$$
D_r(P)=\sum_{(x,y)\in P}q^{|y-r|}.
$$
The sum over all integer $r$ is $7|P|\le70n$. For large $n$ at least $n/12$ of these interior single-run rows have $D_r\le K$. Their lengths are at most $K$. Choose the most frequent length, resolving ties by the least length. In those rows greedily select the lowest available, then the next at least $R=64$ rows higher, and repeat. The selected rows $r_1<\cdots<r_m$ have one common length $\ell$ and
$$
m\ge n/(12KR).
$$

At any selected row reverse the sign of its horizontal increment while keeping its entering vertex fixed. Translate every subsequent vertex by the resulting horizontal shift $\pm2\ell$. The shift is even, so the brick-wall adjacency is preserved. Everything before that row lies strictly lower and everything after it strictly higher. The new path is simple, with the same start, and the terminal column is free. The row counts, lengths, vertical crossings, loads and selection rule are all unchanged. The changes commute, so they partition the retained paths into classes indexed within each class by all $m$ signs $\omega_i\in\{-1,1\}$. The terminal column is a constant depending on the class plus $\ell\sum_i\omega_i$.

## Log weights have small mixed differences

In a class put $F(\omega)=\log w(P_\omega)$ and write $\delta_i$ for the difference between signs $+$ and $-$ at $i$ with the rest fixed. Order the vacancy factors by path order. Each term is twice a log vacancy in the plane after deleting all predecessors. Up to the start of a flipped row $r_i$ the terms agree. On that row each log vacancy changes by at most $\log4$. Above it we compare after translating the upper piece back. At a vertex on row $y>r_i$ the earlier deletions now agree within radius $y-r_i-1$ since the disagreement is confined to rows at most $r_i$. Thus
$$
|\delta_i F|\le 2(\log4)K(1+q^{-1})=:A . \tag{2}
$$

For $i<j$ all terms preceding row $r_j$ cancel in the difference at $j$. On the remaining terms, for either fixed choice at $j$, changing $i$ uses the same translation and locality bound just given. Therefore
$$
|\delta_i\delta_j F|
\le4(\log4)K q^{r_j-r_i-1}
\le4(\log4)K q^{R(j-i)-1}=:d_{j-i}.
\tag{3}
$$
Importantly this is uniform in every other sign, since the load at $r_j$ is invariant.

## A positive expansion with free signs

Here is an elementary way to pass from (2)–(3) to a point-mass estimate without treating the signs as independent. For an interval $[i,j]$, let $F_{ij}$ denote $F$ with only those coordinates allowed to retain their assigned signs and all outside coordinates set to $-$. Use $F_\varnothing$ for the all-minus value and for empty intervals. Put $f_i=F_{ii}-F_\varnothing$ and for $i<j$ set
$$
\psi_{ij}=F_{ij}-F_{i+1,j}-F_{i,j-1}+F_{i+1,j-1}.
$$
Telescoping gives $F=F_\varnothing+\sum_i f_i+\sum_{i<j}\psi_{ij}$. Each $\psi_{ij}$ depends only on its interval and has absolute value at most $d_{j-i}$ by (3). Each one-site law proportional to $e^{f_i}$ gives both signs probability at least $p=(1+e^A)^{-1}>0$ by (2).

Write each interval factor as
$$
e^{\psi_{ij}}=e^{-d_{j-i}}\big[1+(e^{\psi_{ij}+d_{j-i}}-1)\big].
$$
Expand the product with nonnegative weights, calling an interval active when its second term is chosen. The joint law of signs and activities has the desired sign marginal proportional to $e^F$. Conditional on the signs, activations are independent, with probabilities at most $2d_{j-i}$. If $Y$ counts the sum of lengths of active intervals **including** both endpoints, its conditional mean and variance satisfy
$$
\mathbb E[Y\mid\omega]\le m\sum_{s\ge1}2(s+1)d_s <m/8,\qquad
\operatorname{Var}(Y\mid\omega)\le m\sum_{s\ge1}2(s+1)^2d_s=O(m).
$$
For the strict inequality use $\log4<2$ and $q^{64}<10^{-7}$ in the geometric series. Thus $\Pr(Y>m/2)=O(1/m)$ uniformly in the class.

In the opposite conditioning, fix the active intervals and the signs they cover. The uncovered signs are independent with their one-site laws, since no remaining interval factor involves them. If $Y\le m/2$ at least $m/2$ signs are uncovered. Their sum has maximal atom $O_{p}(m^{-1/2})$. Indeed write each of the corresponding zero-one variables as a mixture, choosing a fair coin with probability $2p$ and a residual law otherwise, independently across sites. Except with probability $O_{p}(1/m)$ at least $pm/2$ fair coins are chosen by Chebyshev. Conditioning on their locations and all other outcomes, the binomial maximal atom is $O_{p}(m^{-1/2})$. Subscripts on the big-O constants denote dependence on the fixed number $p$.

Since all lengths are equal, this proves the same atom bound for the terminal column. Summing over classes and adding back the negligible discarded paths proves (1).

## Consequences

For winding loops of length less than $5H$, the bridge comparison bounds the density by a constant times the weight of plane paths from $(0,1)$ to $(0,H)$. To see this directly, each loop admits more than $H/4$ single crossings. The sum of slab loads over all cuts is at most $8\cdot5H$, so at least $H/8$ cuts are single with load at most 320. Cut there and compare to the plane by vacancy locality. Sum over the $HN_H/2$ equivalent upward edges and divide by $H/8$ and the width, allowing the alternating factor two. The remaining density from longer loops is $O((2B)^{5H})$ by the winding estimate. Hence
$$
\rho_H\le C\,\tau^H/\sqrt H.
$$
Together with the Gaussian-tail lower bound of [the slab estimate](slab-load.md), this gives $\rho_H\asymp\Delta_H\asymp\tau^H/\sqrt H$ on even heights. This is a comparison up to constants, without an asymptotic coefficient.

For odd $n$ the reflection covariance kernel on the even columns is positive semidefinite, so each entry is at most its common diagonal $C_{(0,0),(0,n)}$ by Cauchy–Schwarz. The Gaussian row tail and $g_n\asymp\tau^n$ place at least $c\tau^n$ mass on $O(\sqrt n)$ such columns. Thus $C_{(0,0),(0,n)}\asymp\tau^n/\sqrt n$ on odd rows, and the neighbor comparison extends the result to even rows.
