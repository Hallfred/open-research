# How much mass survives a wall?

**Candidate proof · 29 December 2026.** Keep the unit-activity matching model on the full honeycomb plane. A wall restricts the **paths in the sum**. No edge or vertex of the matching environment is removed by the wall. For any finite path $P$ let $w(P)$ be its squared plane deletion ratio.

For sites $a,b$ at vertical distance $n\ge1$, both with horizontal coordinate at least zero, we propose
$$
 \sum_{\substack{P:a\to b\\\min x(P)\ge0}} w(P)
 \ \le\ C\frac{\tau^n}{\sqrt n}
  \min\!\left(1,\frac{x(a)+1}{\sqrt n}\right)
  \min\!\left(1,\frac{x(b)+1}{\sqrt n}\right).
 \tag{1}
$$
The sum includes paths leaving the slab between the endpoint rows. Our main tool is a counting argument at the global minimum. To allow a starting distance $w$ from the wall, insert a bridge of length proportional to $(w+1)^2$ that goes farther left than either of the two paths attached to it. The global minimum locates the bridge with a bounded number of possible offsets **per bridge row**. This avoids paying for a specified narrow shape of length proportional to $w$.

## 1. An averaged bound for paths with a free end

Use the [slab convention](slab-load.md). A path of height $s$ is confined to rows $1,\ldots,s$, starts at $(0,1)$ and ends at $(t,s)$ with $t+s$ even. The upward edges entering and leaving are implicit. For either end define its load by summing $q^d$ over all path vertices, $q=3/4$, where $d$ is the distance in rows to that end row. Impose a bound $K=1536$ on **each end separately**. For integer $w\ge0$ let
$$
 m_s(w)=\tau^{-s}\sum_{\min x(P)\ge-w} w(P)
$$
over these paths and all permitted terminal columns. In this formula $w$ without an argument is a distance. The [row bounds](slab-load.md) give $m_s(w)\le C$ uniformly, including $s=1$ by the stopped-path sum.

For each $w$ fix a sufficiently large odd $b$ with $b\asymp (w+1)^2$. We need a collection of height-$b$ slab paths with the same endpoint parities, bounded end loads, terminal displacement strictly less than $-w$, and total weight at least $c\tau^b$. Before restricting the displacement, the [slab construction through the appended horizontal step](slab-load.md#returning-to-a-winding-loop) supplies total weight at least $c_0\tau^b$ and fixed load bounds. The load bounds for these auxiliary paths may be larger than $K$. Enlarge to the union with its horizontal reflection. Each terminal column has weight at most $C\tau^b/\sqrt b$ by [run reversal](row-anticoncentration.md). Choosing the constant in $b$ large enough uniformly in $w$ puts less than half the mass at $|t|\le w$. Symmetry supplies the desired collection.

Take paths of heights $s,t$ from $m_s(w),m_t(w)$ and two independent choices from this collection. Concatenate in the following order.

1. Reverse the first height-$s$ path in time and reflect its rows. Translate its old terminal column to zero.
2. Append the first auxiliary path, moving left by more than $w$.
3. Append the second auxiliary path reversed in time and reflected in its rows, now moving right by more than $w$.
4. Append the height-$t$ path in its original direction.

Translate each next path so the two ends meet across one upward edge. For a block of height $j$ with terminal column $u$, the reversal in normalized coordinates is $(x,y)\mapsto(x-u,j+1-y)$, followed by reading the vertices backwards. This preserves the graph since $u+j$ is even. Subsequent translations are parity preserving. The four blocks occupy disjoint rows. The squared weight of the output is at least a fixed positive constant times the product of input weights by [slab locality](bridges.md#locality-and-cut-costs), since there are just four pieces with bounded end loads.

At the junction between the two auxiliary paths the horizontal coordinate is strictly smaller than every coordinate of either outside path. Thus every global minimum lies in the middle $2b$ rows. Fixing one such row of the output, for example the least row attaining its minimum, leaves at most $2b$ choices of $s$. Given $s$ and the total height, all four blocks are recovered uniquely by cutting at their prescribed rows and undoing the translations and reversals. For a fixed total height $j$ the output weight summed over paths is at most $C\tau^j$. Summing over $1\le s,t\le n$ gives at most $2n$ possible total heights. After normalization,
$$
 \left(\sum_{s=1}^n m_s(w)\right)^2
 \le C n b,\qquad
 \sum_{s=1}^n m_s(w)\le C(w+1)\sqrt n.
 \tag{2}
$$
There is no endpoint match constraint between the two auxiliary displacements.

## 2. A single height

For a path with net vertical displacement $d$ call the cut at level $j$ usable if it is crossed exactly once and its load is at most $K$. The load here is
$$
 D_j=\sum_{(x,y)\in P} q^{\min(|y-j|,|y-j-1|)} .
$$
It sums to at most $8|P|$ over all integer levels. At a usable cut the portions on opposite sides occupy distinct half-planes of rows. Each portion has load at most $K$ at the cut, and squared weights compare in both directions up to constants by locality. This argument uses ordinary row distance throughout this note.

The [run counts](row-anticoncentration.md#many-reversible-horizontal-runs) and [open-path bound](bridges.md#a-uniform-estimate-for-open-paths) show that paths from a fixed start with more than $11n/6$ vertical steps or at least $10n$ vertices have mass $O(\tau^n e^{-cn})$. Here $(2\cdot0.3172)^{10}<\tau$. On other paths from row 1 to row $n$, the number of single crossings among the $n-1$ intermediate boundaries is at least $(3(n-1)-11n/6)/2$. At most $80n/K$ have excessive load. In particular at least $n/3$ cuts are usable for all large $n$.

Split a height-$n$ constrained path at each usable cut $s$. Its first block satisfies the definition in $m_s(w)$, since its original end load at the bottom can only decrease. At the top of this portion its separate load is bounded by the usable cut load. Bound the remaining part by the unrestricted row sum $C\tau^{n-s}$ from its forced start. Counting each good path at least $n/3$ times gives
$$
 m_n(w)\le Ce^{-cn}+\frac Cn\sum_{s<n}m_s(w)
    \le C\min(1,(w+1)/\sqrt n).
 \tag{3}
$$
In the last step use (2) together with the original uniform upper bound. Increase the constant for the finitely many small $n$.

## 3. The first and last cuts of an unconstrained-height path

Take the lower endpoint $a$ on row 0 and the upper $b$ on row $n$, translating both columns and the wall together if necessary. Until the last step we measure columns from the wall. For paths staying to its right, use the same good cuts. Paths with fewer than $n/3$ usable cuts are exponentially negligible by the preceding count, which applies to full-plane paths as well.

Let the first usable boundary be between rows $i$ and $i+1$, where $i\ge0$. Retain the prefix through its last site at that boundary, with $L$ vertices and $V$ vertical steps before the join. For all such prefixes from the specified endpoint, even dropping the wall constraint, the sum at length at least $l$ obeys
$$
 \sum w(\text{prefix}) \le C \tau^i e^{-c(i+l)}. \tag{4}
$$
Indeed if $V\le11 i/6$, at least $7i/12$ of the $i$ lower boundaries above the starting row and up to the chosen cut (levels $0,\ldots,i-1$) are crossed just once. Each must have excessive load. The prefix contributes at most $8L$ to their total. The part above the join contributes at most $K\sum_{h\ge1}q^h=3K$. Thus $8L+3K\ge(7i/12)K$, forcing $L\ge16 i$ for all sufficiently large $i$. The alternative $V>11 i/6$ has the same exponential saving relative to $\tau^i$ by the open-path counts. There is also an unconditional bound $Ce^{-c_0 l}$, since $2\cdot0.3172<1$. Taking a small positive power of the latter bound and the complementary power of the former gives (4). This proof covers arbitrary excursions below the initial row. Reversing the argument gives the same bound at the last cut, with $i$ replaced by the distance $j$ from the upper endpoint to the last piece's lower row.

## 4. Two free ends and a middle section

By (4), cases with $i$ or $j$ larger than $n/100$ have total mass $O(\tau^n e^{-c'n})$. For example split at the first usable cut and sum the rest by its unrestricted row bound from the forced start. The comparison at that cut costs only a constant. Ignore bounded changes of one row in powers of $\tau$.

On the remaining paths select two other usable cuts between the first and last, making three intervening slabs, each of height at least $n/30$ for all sufficiently large $n$. There are at least $c n^2$ choices. For instance among the ordered usable cuts take ranks between $n/16$ and $n/12$ for the first selection and between $n/5$ and $n/4$ for the second, rounding inward. Rank differences bound vertical distances from below. All five pieces have a joint weight at most a constant times the product of their plane weights, by sequential locality at the four usable cuts. The two exterior pieces need only the load at the cut facing the rest.

Fix $i,j$ and the two intermediate cut levels. For fixed exterior pieces of lengths $L,L'$ we may bound the first and third intervening slabs by (3), read from the near endpoint. Their starting distances from the wall are at most $x(a)+L$ and $x(b)+L'$ respectively. Sum freely over their other endpoints. For any resulting choice, the middle slab has fixed endpoints. Its weight sum is at most $C\tau^s/\sqrt n$ for height $s\ge n/30$ by the local upper bound, even after dropping the wall there. Thus the product incurs the two factors in (1), times at most $C(1+L)(1+L')$. Sum these factors against (4) at the two ends and then sum over $i,j$. The normalizing exponents add to $n-1$ because there are $n+1$ rows between the endpoint levels inclusive and the outer row differences exclude the two joins. The constant absorbs the missing power of $\tau$.

Finally there are at most $n^2$ choices of intermediate levels. Divide by the lower bound $c n^2$ on multiplicity. All discarded exponential errors are bounded by $C\tau^n/n^{3/2}$, and small heights are covered by increasing $C$. This proves (1).
