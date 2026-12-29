# The exponential cost of winding twice on separate loops

**Candidate proof · 29 December 2026.** Work at unit activities on the even-height honeycomb torus in the [pair criterion](pair-criterion.md). There are two independent uniform matchings. Mark each short odd vertical loop by its first column after the gap in its projection. In the reference torus the horizontal period is $N_H=256H$. This proof uses the [single-loop rate](bridges.md), the [deletion bound](winding.md) and the [two-path inequality](path-cap.md). All height limits are through even heights.

Write $p_{H,d}$ for the probability of short marked loops at $0,d$, $\rho_H$ for the short mark marginal, and $P_H=\sum_{d=1}^{40H}p_{H,d}$. The cutoff is $12H$ vertices per loop. Recall $\rho_H^{1/H}\to\tau$ and $0.133893<\tau<0.13394938$. The increasing-height question is whether $J_H/\rho_H^2$ remains bounded, where
$$
 J_H=\sum_{d=1}^{40H}\frac{(p_{H,d}-\rho_H^2)^2}{p_{H,d}+\rho_H^2}.
$$

## Result

For **every** sequence $2\le d_H=o(H)$,
$$
  \lim P_H^{1/H}=\lim p_{H,d_H}^{1/H}=\tau^2,\qquad
  P_H=O(H\tau^{2H}).
  \tag{1}
$$
In particular,
$$
  \lim J_H^{1/H}=\tau^2,\qquad
  \lim (J_H/\rho_H^2)^{1/H}
  =\lim(p_{H,d_H}/\rho_H^2)^{1/H}=1 .
  \tag{2}
$$
Distance one is excluded geometrically. The [prescribed zigzags](exclusion.md) at distance two have an exponential enhancement relative to their own individual weights. The sum over **all** short shapes at distance two cannot have that enhancement relative to the full single-loop law.

For even target widths $N\ge100H$ this puts the change from independent positions to detectable dependence at exponential base $\tau^{-2}$. For $\limsup N^{1/H}<\tau^{-2}$ the proposed Poisson distance tends to zero. For $\liminf N^{1/H}>\tau^{-2}$ even the optimum over unequal deterministic Poisson means tends to distance one. These statements use the [pair criterion](pair-criterion.md) and require no assumption on the subexponential factor. Behaviour at the critical base is still a separate problem.

The proof has two directions. Cut and repeat pairs to transfer the rate at large separations to any prescribed pair of minima. For the reverse inequality compare the sum of squared deletion weights of disjoint paths with single-path sums. Sections 5–6 give equivalent strip limits and [finite checks](verification/pair_strips.py).

## 1. A positive density of simultaneous cuts

For any union $S$ of two vertex-disjoint specified loops, write
$$
 w_G(S)=\left[Z(G-S)/Z(G)\right]^2.
$$
Their joint probability is $4w_G(S)$. Every short loop has horizontal span at most $6H$ on its lift. Orient each vertically winding loop with positive signed vertical displacement. For each row boundary it crosses that boundary an odd number of times, since the net crossing number is the positive odd winding. A **common cut** is a boundary crossed exactly once by each loop. Each crossing there is upward.

Let $V$ be the total number of vertical steps in the two loops and $u$ the number of common cuts. Each common cut has two vertical steps and every other cut has at least four. Hence $V\ge4H-2u$. In particular $u<3H/10$ implies $V>17H/5$.

Here is a count that keeps the horizontal spacing between vertical edges. Use the bound $w_G(S)\le B^{|S|}$ with $B=0.3172$ from equation (3) of the [winding note](winding.md), valid for an entire union of disjoint cycles each of length at least 56. Every loop here has length at least $2H$. Root each at a directed vertical edge and encode the rest by horizontal runs between successive vertical steps, including the last run back to the root. Each run has positive length, has two possible signs, and cannot reverse before its end. The vertical direction after the run is forced by the lattice, since there is exactly one vertical edge at its endpoint. Thus per vertical step, including the following run, the unrestricted weight sum is at most
$$
 a=\sum_{r\ge1}2B^{1+r}=\frac{2B^2}{1-B}<0.295.
$$
The choices of roots and of the two vertical step counts are polynomial in $H$, including the reference width. Ignoring closure, self-avoidance and the prescribed minima can only increase this estimate. Consequently the contribution to $P_H$ of all pairs with fewer than $3H/10$ common cuts is at most
$$
 O\big(H^C\beta^H\big),\qquad
 \beta=(0.295)^{17/5}<0.01576<\tau^2 .
 \tag{3}
$$
Here and below $C$ in a polynomial may be increased by an absolute amount. The value in (3) can also be checked by raising to the fifth power. For comparison, $P_H\ge p_{H,40H}=(1+o(1))\rho_H^2$ by the disjoint-neighborhood locality estimate of the [pair criterion](pair-criterion.md). At distance $40H$ the possible labels are separated by many multiples of $H$, so one may condition on any first label and sum the multiplicative error for the other one. In particular (3) is negligible at the scale of $P_H$.

At a common cut label the rows above the cut $1,\ldots,H$, and define the load of the union in these coordinates by
$$
 D=\sum_{(x,y)\in S}\left(q^{y-1}+q^{H-y}\right),\qquad q=3/4.
$$
A cut with $D\le L_0=1536$ is called usable. Summing the loads over all $H$ boundaries, ignoring the common-cut requirement, gives at most $8|S|\le192H$. At most $H/8$ boundaries therefore have load greater than $L_0$. Apart from the error (3), there are at least $H/8$ usable common cuts per pair.

## 2. A symmetric matrix indexed by the separation at a cut

For each even $h\ge28$ use gap indices $k,l\in\{2,4,\ldots,52h\}$. In rows $1,\ldots,h$ of the plane consider ordered disjoint simple paths from $(0,1),(k,1)$ to $(x,h),(x+l,h)$, respectively, where $x$ is any even integer. All paths are confined to the indicated rows, and are allowed to touch either boundary row more than once. Each path has at most $12h$ vertices. Require that the union have the displayed load $D\le L_0$ with $H$ replaced by $h$. Define $M_h(k,l;x)$ by summing the squared **plane** deletion weights $w_\infty$ of the unions and set
$$
 M_h(k,l)=\sum_x M_h(k,l;x).
$$
These are finite sums, with $|x|\le12h$. Translation by $-x$ and reflection $y\mapsto h+1-y$ exchange the two ends, preserving the brick-wall graph and the weights. Thus $M_h(k,l;x)=M_h(l,k;-x)$, and $M_h$ is symmetric. Write $\|M_h\|$ for its Euclidean operator norm.

When stacking these sets vertically, the squared weight of a union on the final torus is at least the product of the plane weights times $c$ for each such block, where
$$
 c=\exp[-2(\log4)L_0].
$$
For a single block the reverse comparison has factor $c^{-1}$. Indeed, order the deletions block by block. For each vertex in a block its sequential vacancy log changes by at most $(\log4)q^{\min(y-1,h-y)}$ by the [locality bound](bridges.md#locality-and-cut-costs), even after any deletions in other blocks. The sum of these discounts is bounded by its load. The horizontal period of the final torus is $256$ times its total height and is much larger than each block's span, including gap and both excursions. Thus the comparison uses genuine plane balls inside the block. The same reasoning permits a fixed extra block of any finite load with a separate positive cost.

For each usable common cut of a pair in $P_H$, lift the two minima to $0,d$, $1\le d\le40H$, and choose the smaller of the two crossing columns as origin in that lift. The larger crossing column differs by at most $46H$, and the difference is even by the upward-edge parity. Removing the two crossing edges gives paths of the form counted by $M_H(k,k;0)$. Indeed each loop has zero horizontal winding, and the two endpoints of its cut edge have the same column. To account for translations note that $N_H P_H$ is the sum over all possible initial columns and positive offsets of the probabilities of the two marks. For each cut height there are at most $N_H$ origin choices. The cut paths and origin reconstruct the two loops, and their marks determine which is first since the allowed positive offset is below $N_H/2$. The uniqueness of a short mark at a site gives exactly the label sum for these probabilities. Counting at least $H/8$ cuts per pair and using the comparison above gives
$$
 P_H\le 32c^{-1}\operatorname{tr}M_H + O(H^C\beta^H)
 \le 832c^{-1} H\|M_H\|+O(H^C\beta^H).
 \tag{4}
$$
The trace may contain paths with nonzero horizontal displacement, which only enlarges the upper bound.

## 3. Repetition with two prescribed minima

Fix $h$ and an integer $m\ge1$. Concatenate $m$ arbitrary path blocks in order. Equal gap states at a join determine the horizontal translation of the next block. This translation is even, and the omitted upward edges at every join are legal since $h$ and all endpoint columns are even. The paths remain simple and disjoint since successive blocks have disjoint rows. The product of the plane weights, summed for fixed starting and ending gaps $k,l$ and fixed total left displacement $x$, is denoted by $A_m(k,l;x)$. Thus
$$
 \sum_x A_m(k,l;x)=(M_h^m)_{kl},\qquad |x|\le12mh .
$$
A choice of $k,l,x$ satisfies
$$
 A_m(k,l;x)\ge\frac{\|M_h\|^m}{(26h)(24mh+1)} .
 \tag{5}
$$
Indeed $\|M_h^m\|=\|M_h\|^m$ by symmetry, and the norm of a nonnegative matrix is at most its dimension times its largest entry. Fix such a triple. Follow any stack in this sum by the vertical reflection of any independent stack with the same triple. Their ends join. The resulting $2mh$ rows constitute one excursion from left coordinate zero and gap $k$ back to those same coordinates, with summed product of plane weights $A_m(k,l;x)^2$. Each excursion has horizontal span bounded independently of how many times it is subsequently repeated, since every repetition returns to the same two coordinates. This last point is crucial for fixed marks.

Fix any integer $d\ge2$. Choose an even translation $R$ large enough that all repeated excursions have both paths strictly to the right of column $d$, for example $R=2\lceil (24mh+52h+d+4)/2\rceil$. Their common starting and ending coordinates become $R,R+k$. We can add one finite excursion that reaches minima $0,d$ and returns to $R,R+k$.

A row step in this extra excursion consists of a horizontal unit step for each path, followed by the upward join to the next row. Let $d'$ be the larger of $k$ and the least even integer at least $d$. Use the following list of horizontal steps.

- Make $d'-k$ steps with the right path moving right and the left alternating from $R$ to $R+1$ and back. This ends at $R,R+d'$.
- Make $R$ steps to the left for both paths, ending at $0,d'$.
- Make $d'-d$ steps to the left on the right path. The left path alternates from 0 to 1 and back.
- Retrace the list in reverse order with opposite horizontal increments to return to $R,R+k$ on fresh rows. The excursion has even height.

The shrinking part on the outward list starts at $0,d'$ and ends at $(0,d)$ if $d$ is even or $(1,d)$ if $d$ is odd. In the latter case $d\ge3$. The two horizontal edges in each row are disjoint, including the last shrinking step. At every upward join the starting horizontal parity has flipped, exactly as required.

For a target even height $n$ large compared with the fixed $h,m,d$, use as many full $2mh$-row excursions as fit after reserving this extra excursion. Fill the remaining even number of rows, fewer than $2mh$, by parallel right-then-left zigzags at $R,R+k$. Close across the final seam. The total height is $n$, each loop has exactly one upward crossing of the final seam and neither loop crosses the horizontal period. The lengths are at most $12n$ each. The marks of the two loops are exactly $0,d$. In a given construction the intervals of rows in the decomposition are fixed, so recovering the two geometric loops also recovers the entire ordered sequence of chosen stacks. The two alternating colors per loop give the usual probability factor four.

If $s$ is the number of repeated excursions then $2mhs/n\to1$. The fixed extra excursion and bounded remainder cost a positive factor independent of $n$. The lower comparison in Section 2 yields
$$
 p_{n,d}\ge C_{h,m,d}\left[c^{2m} A_m(k,l;x)^2\right]^s
$$
with $C_{h,m,d}>0$. Taking roots in $n$ for fixed $h,m$, and then using (5) and letting $m\to\infty$, gives
$$
 \liminf_n p_{n,d}^{1/n}\ge(c\|M_h\|)^{1/h}.
$$
Everything in this lower construction lies in a fixed finite horizontal interval depending only on $h,m,d$.

## 4. Evaluating the common rate

Set
$$
 \Lambda=\sup_{\substack{h\ge28\\h\ {\rm even}}}(c\|M_h\|)^{1/h}.
 \tag{6}
$$
The lower construction shows that $\liminf P_H^{1/H}\ge\Lambda$. Inequality (4) gives $\limsup P_H^{1/H}\le\max(\Lambda,\beta)$. The distant pair lower bound gives $\liminf P_H^{1/H}\ge\tau^2>\beta$, so $\Lambda\ge\tau^2$ and both limits equal $\Lambda$. The lower construction and $p_{H,d}\le P_H$ give $\lim p_{H,d}^{1/H}=\Lambda$ at each fixed $d\ge2$.

Write $C_{uv}=|\operatorname{Cov}(M_u,M_v)|$ in the plane and $L_j$ for its sum from the origin to row $j$. For the bottom endpoints $a,b$ and top endpoints $f,g$ of an entry $M_h(k,l;x)$ the [path inequality](path-cap.md) gives
$$
 M_h(k,l;x)\le
   \left(\sqrt{C_{af}C_{bg}}+\sqrt{C_{ag}C_{bf}}\right)^2
   \le 2(C_{af}C_{bg}+C_{ag}C_{bf}).
$$
Apply the inequality in a finite free box containing the paths and let the box grow. Only the left side is restricted to the slab, the prescribed pairing, the length cutoff and the load cap. On the right the covariance formula involves two vertices at a time, so ordinary vacancy locality suffices to pass to the limit.

The map $(x,l)\mapsto(f,g)$ is injective. Sum over all ordered endpoints on the top row as an upper bound. From either odd bottom endpoint, dropping the first vertex of a path leaves a path starting at an even neighbor and only increases the deletion weight. There are two horizontal choices and one downward choice. Thus
$$
 \|M_h\|\le \max_k\sum_l M_h(k,l)
       \le4(2L_{h-1}+L_h)^2 .
$$
The [correlation theorem](bridges.md) gives $\lim L_h^{1/h}=\tau$. Taking roots in (4) proves $\Lambda\le\tau^2$. Therefore $\Lambda=\tau^2$ and (6) itself gives $\|M_h\|\le c^{-1}\tau^{2h}$ at **every** even $h\ge28$. Using (4) again proves the finite-order bound in (1).

One may also allow the mark separation in (1) to vary with the final height $n$, provided $2\le d_n=o(n)$. Indeed in the lower construction $R$, the height of the extra excursion and its number of vertices are $O_{h,m}(1+d_n)$. For these vertices alone use the elementary lower bound $1/16$ per squared deletion factor. Their total cost is $\exp[-o(n)]$ and the repeated excursions still fill a fraction tending to one. The upper bound uses $P_n$ as before.

Finally $p_{H,1}=0$ by [exclusion](exclusion.md), and each summand in $J_H$ is at most $p_{H,d}+\rho_H^2$. This gives
$$
  \rho_H^2\le J_H\le P_H+40H\rho_H^2 . \tag{7}
$$
Take roots to obtain (2).

## 5. A formula from fixed-width transfers

Fix $d\ge2$. Use a cylinder of even height $n$ with free horizontal ends, active columns $0,\ldots,W-1$ and $b$ extra buffer columns on each side. Require two distinguished odd loops to be confined to the active columns with minima $0,d$. Here $W\ge d+2$. Let $Q_n(W,b,d)$ be the probability of this event for the two uniform matchings, allowing all lengths and all additional loops elsewhere. Define
$$
 a(W,b,d)=\limsup_{n\to\infty} Q_n(W,b,d)^{1/n},
 \qquad \epsilon(W,b)=2(\log4)W(3/4)^b .
$$
Then
$$
 \Lambda=\sup_{W,b} e^{-\epsilon(W,b)}a(W,b,d)
 =\lim_{\substack{W\to\infty\\W(3/4)^b\to0}}a(W,b,d).
 \tag{8}
$$

Indeed, impose the ordinary $12n$ length cutoff temporarily. Every permitted pair is a valid torus pair once the reference width exceeds the whole strip with ample slack. For any pair there are at most $W n$ vertices. By sequential vacancy locality its weight changes by factors between $\exp(-n\epsilon)$ and $\exp(n\epsilon)$ when replacing the strip by the reference torus. This includes sites in the edge columns of the active interval. Distinct labels with a prescribed minimum cannot coexist, by the planar exclusion argument. Consequently we can sum these termwise comparisons. The original strip probability differs from the truncated one by at most $8Wn\,2^{-12n}$ by the rooted length bound on the free cylinder. The latter applies in arbitrary vertex-deleted graphs, including this strip realized by deleting columns from a wider torus. Since $2^{-12}<\tau^2\le\Lambda$, this gives $e^{-\epsilon}a(W,b,d)\le\Lambda$.

For the reverse inequality take the lower construction of Section 3. Its horizontal width is bounded by a number $W_0(h,m,d)$ independent of the final height $n$. Every $W\ge W_0$ therefore contains these pairs. Comparing in the opposite direction gives
$$
 a(W,b,d)\ge e^{-\epsilon(W,b)}
       \left[c^{2m}A_m(k,l;x)^2\right]^{1/(2mh)}.
$$
Let $W$ increase with $W(3/4)^b\to0$, then let $m\to\infty$ and take the supremum in $h$. This proves (8).

At fixed $W,b$, $a(W,b,d)$ is the ratio of computable algebraic growth rates. To see this, cut the vertical seam and take one row at a time. Remember the finitely many initial seam occupations for each residual matching, and the initial seam edges reserved for the distinguished paths of each of the two labels. Within the active interval the distinguished vertices have degree two in their respective label and are forbidden in both residual matchings. Other vertices allow arbitrary matching choices in each color. Keep pairings of the open strand ends, including the persistent bottom seam ends, and the two bits recording visits to the prescribed minima. Disallow sites left of a label's designated minimum. Reject any premature closed distinguished component, since each required cycle uses the seam oddly. At the end identify the seam occupations, requiring a single cycle per label with an odd number of seam edges and with the minimum attained. Multiplying by four supplies the alternating color assignments. This is a finite nonnegative row transfer with a two-row repeating pattern and finitely many initial and final states. Unmarked residual paths and loops require no extra connectivity constraints.

For the numerator take the square root of the largest spectral radius of a two-row strongly connected component accessible from an allowed initial state and leading to its compatible final state. Initial seam choices may be carried as persistent state data. The square root converts from two-row growth to one-row growth. This gives the limit superior even with periodic components, by the finite nonnegative matrix path expansion. The denominator is the square of the ordinary single-matching partition function with a standard two-row transfer. Its per-row growth exists since the empty seam communicates with every legal mask and has a self-loop. These statements give the stated ratio.

## 6. A smaller transfer for the same rate

The fixed-width calculation for $d=2$ admits a useful further restriction. Take even active width $W\ge4$ and even buffer $b\ge0$ so that the actual width is $U=W+2b$. Choose the vertical seam between the last row and row 1. Require each marked loop to cross the seam exactly once, at active columns 0 and 2 respectively. Require both residual matchings to have no other seam edge. Denote the resulting restricted probability by $Q_n^\circ$ and its height-root limit superior by $a^\circ(W,b)$.

Both minima are forced. The first loop uses column zero, the second uses column two, and identical or adjacent starts are forbidden. Thus $a^\circ\le a(W,b,2)$. Conversely in Section 3 with $d=2$ the middle of the extra excursion reaches exactly $0,2$ at an even row boundary. Move that boundary to the seam by translating vertically by an even number of rows. The two prescribed loops each cross this boundary once. Emptying the other seam edges of the residual matchings loses a factor at most $2^U$ in their combined count since each layer has at most $U/2$ such possible edges, and adding an edge increases a matching count by a factor at most two. This loss is independent of $n$. The proof of (8) now works verbatim with $a^\circ$ and even widths and buffers.

### State and update

The [strip program](verification/pair_strips.py) uses the total width $U$ as its positional argument. A row has $U/2$ incoming vertical slots alternating with $U/2$ outgoing slots. Reflecting the strip horizontally after each row lets every row use the same scan from an incoming site to its outgoing neighbor. Two reflections restore the original orientation.

Use a root with two unpaired through ends at slots $b/2,b/2+1$ and zeros elsewhere. During the scan the frontier includes one extra horizontal slot. Ordinary values $0,1,2,3$ are masks of the two residual matchings. A distinguished end is either tied to an initial source or paired to another frontier end of a path that has not met either source. No explicit labels on these paths are needed. The two through ends cannot exchange their order in the planar rectangle. The scan reserves every distinguished vertex from both residual layers.

- At an incoming vertical site with two ordinary inputs, the masks must be disjoint. The outgoing horizontal mask is disjoint from their union.
- With one distinguished end on this site the other input must be empty, and the end continues horizontally. With two distinguished ends concatenate their paths and leave the horizontal output empty. Reject a closed path or a connection of the two sources.
- At the next site with outgoing vertical port, ordinary edges again carry pairwise disjoint masks. An empty horizontal input also permits starting a paired path with one end on each outgoing port. A distinguished horizontal input can continue in either direction with the other output empty.

Reject all distinguished vertices outside the active columns and all nonempty horizontal outputs on the right wall. The combined row operation is a nonnegative matrix $T_2$. Let $T_0$ be the ordinary single-layer operation without through strands. After an even number of rows the restricted probability is exactly
$$
 Q_n^\circ=4\,\frac{(T_2^n)_{oo}}{\operatorname{tr}(T_0^n)^2},
$$
where $o$ is the root. Each accepted geometry has two color assignments on each loop. The denominator is the single-layer torus-in-height count squared. If $r_j$ denotes the spectral radius in the component of the corresponding root then $a^\circ=r_2/r_0^2$. The diagonal return gives this rate along even multiples of any component period, which suffices for the limit superior. The ordinary transfer has a positive path via the empty mask between any legal masks, and a self-loop at the empty mask.

The implementation computes all states reachable from the root, then keeps those that can reach it. It applies the matrix in factored form, one pair of adjacent sites per stage. For $v=T^{79}\mathbf1$, every coordinate on the retained nontrivial component is positive. The smallest and largest ratios $(Tv)_j/v_j$ bracket its spectral radius by the weighted row-sum bound. The companion calculation with one through strand gives $r_1/r_0^2$ and its square for comparison. The endpoint arithmetic uses integers and fractions.

With $b=0$ the following are the restricted strip rates in units of $10^{-9}$.

| Total width | Two-strand component size | Lower | Upper |
|---:|---:|---:|---:|
| 4 | 1 | 14,413,682 | 14,413,683 |
| 6 | 12 | 16,209,921 | 16,209,922 |
| 8 | 99 | 16,833,968 | 16,833,969 |
| 10 | 700 | 17,139,828 | 17,139,880 |
| 12 | 4,569 | 17,319,019 | 17,321,602 |

At the same total width 12, reserving two columns on each side gives 1,584 states and an interval $[13895454,13895455]$ in these units. To replay from the repository root, use

```bash
python3 problems/honeycomb/verification/pair_strips.py 4 6 8 10 12
python3 problems/honeycomb/verification/pair_strips.py --buffer 2 8 10 12
```

The script also checks 3,432 prescribed-minima excursions and compares sixteen finite transfer counts with a distinct direct construction. That construction enumerates disjoint paths with prescribed starting and ending sites in the open slab, then counts remaining matchings by vertex deletion. It covers one and two paths, including active strips with buffers. Odd buffers in the finite tests shift the selected seam positions by one column and serve only to check the implementation.

The unbuffered numbers are below $\tau^2$ at these widths. Equation (8) requires adequate buffering as width grows. These finite-width data alone give no upper bound on $\Lambda$. The equality with $\tau^2$ follows from the path argument in Section 4.

### Two unsuccessful shortcuts

1. Comparing pairs label by label with the product of marginal label weights fails. Two neighboring prescribed zigzags have exponential enhancement in the [exclusion note](exclusion.md). Removing overlap geometrically cannot simply discard this attraction.
2. Consider changing an overlay of matchings on $G$ and $G-C-D$ to one on $G-C$ and $G-D$ by interchanging layers along components meeting $D$. This works on components missing $C$. A component joining $C$ to $D$ would simultaneously interchange its occupied endpoint at $C$, so the argument gives no injection in general. Such components already occur across a single horizontal edge between prescribed neighboring zigzags.
