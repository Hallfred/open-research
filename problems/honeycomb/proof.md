# Honeycomb entropy derivation and audit

## Quantity and limit

Use the [catalogue convention](https://lefttosolve.com/physics/p/honeycomb-lattice-monomer-dimer-entropy).
On rows 1 through m and columns 1 through n join horizontal neighbours.
Join (i,j) to (i+1,j) exactly when i+j is even and both are in the box.
Boundaries are free. Write Z(t) for the sum of t raised to the size of each
matching, including the empty matching. Monomer weight is one. We seek

    h = lim log Z(1)/(mn),   min(m,n) → ∞,

in dimensionless natural-log units per **vertex**. There is no aspect-ratio
condition. The pressure at unit dimer activity includes every density.
The fixed-density perfect-matching problem uses a different limit.

Here is a derivation of the identity used by [Abért, Csikvári and Hubai
(ACH)](literature.md), including the support bound, to make the assumptions
in our application explicit.

For a finite graph G on N vertices let μ(z) = z^N Z(−1/z²), a monic polynomial.
Differentiating counts uncovered vertices, so μ′ = Σ_v μ_{G−v}. Splitting
at v according to its unmatched or matched status gives

    μ_G = z μ_{G−v} − Σ_{w adjacent to v} μ_{G−v−w}.

Thus R(G,v) = μ_{G−v}/μ_G equals 1/(z − Σ_w R(G−v,w)).
On the tree of simple paths starting at v, children extend by one new
vertex. The root diagonal entry of (zI−A)⁻¹ for its adjacency A satisfies
the same recursion by eliminating the child blocks, including 1/z at a
leaf. These are identities of rational functions. Consequently μ′/(Nμ)
is the mean of these root resolvents. Every zero of μ gives a pole with
residue its multiplicity divided by N, so all zeros are real and their
probability measure is exactly the average root spectral measure.

On such trees with degree at most three, bound each parent-child term
2|ab| by |a|²/√2 + √2 |b|². The root coefficient is at most 3/√2,
and every other one is at most √2 + 2/√2. Hence the adjacency norm
is at most 2√2, also on the infinite tree by density of finitely supported
vectors. Opposite roots pair by parity. With z_i all N roots, including
zeros, factorisation gives

    log Z(t)/N = (1/(2N)) Σ_i log(1+t z_i²)    for t ≥ 0.

For any fixed radius r, at most 2r/m + 2r/n of the sites lie within r
layers of the boundary. Interior rooted lattice balls agree up to
isomorphism. Even-sum translations preserve the edges, and the map
(i,j) ↦ (1−i,j) swaps parities and reverses vertical orientation.
A returning tree walk of length 2k reaches depth at most k. Its count,
the root adjacency moment, therefore converges under uniform site
averaging to the infinite-tree count M_k. Odd moments vanish by
bipartiteness of the tree. Compact support and polynomial approximation
give convergence for continuous integrands, in particular the logarithm.
For ν the image of the infinite root measure under x = z²,

    supp ν ⊆ [0,8],   ∫ x^k dν = M_k,   h = ∫ f dν,   f(x) = log(1+x)/2.

We also get, coefficient by coefficient for k ≥ 1,

    lim [t^k] (t Z′(t)/Z(t))/(mn) = (−1)^(k−1) M_k / 2.            (1)

This follows from the finite product before taking the limit. No Taylor
series at t = 0 is evaluated at t = 1.

## Original calculation

In [moments.cpp](moments.cpp) x is the column and y the row. Subtracting
32 from each preserves parity. The visited array marks exactly the
strict ancestors before entry, and the current site while exploring its
children. A depth-zero call never explores further. Unmarking on return
allows different branches to use the same lattice site. The state in
the tree is a whole path, so revisiting the parent in a tree walk is legal.

Count pairs of steps by s. At a node with children c, a nonempty closed
walk in its descendant tree has a unique first excursion into c and back,
followed by another closed walk at the node. Hence

    F = 1 + s (Σ_c F_c) F.

The nested loops compute a convolution, using already known lower orders.
Induction gives the correct truncation through remaining depth. Every
length-56 return stays within depth 28, and coordinates (including tested
neighbours) remain in [4,60]. All sums are nonnegative. At order j
the child sum is at most 3·3^(2j) with j ≤ 27. Each product and partial
sum fits within the complete return count bound 3^56 < 2^128.
The first 25 entries of [moments.txt](moments.txt) match the even terms
on ACH p. 15. The next four are checked separately below.

For K = 2d, choose d distinct interior nodes and endpoint e equal to 0 or
8. Interpolate f at all points and f′ at the interior ones. Uniqueness in
degree at most K follows from counting zeros with multiplicity, and thus
existence by equal dimensions. At a non-node x subtract a suitable
multiple of (u−e)∏(u−x_i)² from f(u)−P(u) to add a zero at x.
Repeated Rolle gives

    f(x)−P(x) = f^(K+1)(ξ) (x−e) ∏(x−x_i)² / (K+1)!.

The derivative is K!/[2(1+ξ)^(K+1)] > 0. Thus e = 0 gives a lower
polynomial and e = 8 an upper one, including equality at the nodes.

[run.py](run.py) uses K = 28. Its moment equations reproduce every
monomial through K, hence integrate this interpolant exactly given
exact data. At degree zero the derivative entry is zero even though the
code evaluates an inverse of a nonzero interior node. All value weights
are checked positive and sum to one. Derivative weights may have either
sign and multiply the exact 1/[2(1+x)]. All divisions use Fraction.
For u = x/(2+x) ≤ 4/5, f = atanh(u). The 120 retained terms end at
power 239. Replacing every omitted denominator by 241 bounds the positive
tail by u^241/[241(1−u²)]. Taking the partial sum below and adding the
tail bound above therefore preserves the inequalities. Floor below and
negative floor of the negation above at scale 10^15 round outwards.

[verification/hermite.py](verification/hermite.py) directly integrates
cardinal polynomials. At node a take B equal to the normalized product of
the factors at all other nodes with their multiplicities, so B(a)=1.
At an interior node use (1−B′(a)(x−a))B and (x−a)B for value and derivative.
At the endpoint use B alone. For an independent logarithm, divide 1+x
by 2 repeatedly to get y in [1,2], count the divisions q and put v=1−1/y.
Use half of Σ (v^j + q/2^j)/j for j=1 through 96. The omitted part lies
between 0 and (1+q)/(97·2^97). Widen by the worst original atanh tail
on both sides and check the entire result fits each specified rounding
bin. The audit also reconstructs the rounded nodes via the monic
orthogonal recurrence for |x−e|dν. It subtracts the projections of x p_i
onto p_i and p_{i−1} (earlier inner products vanish by symmetry), brackets
all roots by strict sign changes and bisects to a unique rounded integer.
Node quality affects tightness only.

### Symmetry check through K = 32

[verification/symmetric_walks.cpp](verification/symmetric_walks.cpp)
uses triples (a,b,c) of integers with sum 0 or 1, with unit coordinate
steps between the layers. The map to (column,row) = (a−b,c) is bijective.
The parity of column plus row determines the sum, hence a+b and a−b
determine a and b uniquely. From layer 0, increasing a, b or c gives
right, left or up. From layer 1, decreasing them gives the reverse edges.
Permutations of coordinates fix the root and act transitively on its
three children. After the first step, swapping the two unused axes fixes
the entire prefix and interchanges its two children. Thus one representative
suffices at each of these two levels, with multiplicities 3 then 2
**inside** the child sum. Deeper levels use the full first-excursion
recurrence. The previous axis would undo the last step. Other returns to
the prefix are caught by the visited array. Each coordinate stays within
[−32,32], including candidate neighbours. Only the computed prefix of
each child series is read. The earlier integer argument applies with
3^64 < 2^128, including multiplicities.

### Reachable regions through K = 42

[cached_walks.cpp](verification/cached_walks.cpp) retains the symmetry
and excursion recurrence above, with a bounded cache when R = 10 or 6
steps remain. These cuts occur on layer 0 for the even orders used.
Fix the tip at the origin by translating on that layer. Delete **all**
strict ancestors, then take the vertices reachable from the tip within
R steps. The induced subgraph on this set determines the truncated
descendant tree. Every admissible extension stays inside by its own
prefix distances. Conversely any simple extension in this induced graph
avoids all ancestors. Lattice adjacency is fixed by the coordinates.
The reached set therefore suffices as a cache key even if two prefixes
block different sites outside it. Storing only the most recent R steps
of the prefix would lack this justification.

The implementation encodes (a,b) by 64a+b and stores the layer separately.
Each coordinate changes by at most K/2 ≤ 21 in either direction, so the
offset 32 keeps both in [0,63]. Differences used in the lookup also have
magnitude at most 21 in each coordinate since both sites lie on one path.
There is no alias between different offsets. In local coordinates each
axis lies in [−R/2,R/2] throughout R steps. Pack this square in row order,
one mask per layer. At even distances through R−2 neither coordinate can
exceed R/2−1, so left shifts by 1 and R+1 add one to b and a respectively
without crossing the boundary. At odd distances through R−1 neither
coordinate can fall below 1−R/2, so the right shifts are safe as well.
The third direction keeps both coordinates. Alternating dilation with
the appropriate forbidden sites removed gives exactly the two reachable
sets. Each mask uses at most 121 bits.

The two caches compare both full masks at their respective fixed R.
Empty entries have no root bit. Hash collisions only replace entries.
At every node the descendant tree has maximum degree three, so the
adjacency norm estimate above gives at most 8^k returns at order k,
including in each subtree. Thus cached values fit in 32 bits through
k=10. The child sums fit in 3·8^41, and each nonnegative convolution
term and partial sum is bounded by the complete count ≤ 8^42 = 2^126.
The earlier 3^(2K) bound alone would no longer suffice.

## Extracting moments from rectangles

This is an application of the [finite-lattice method](literature.md).
For fixed k ≥ 1 write D(m,n) for the **sum over both phases** of
[t^k] tZ′/Z. Phase 0 is the requested graph and phase 1 reverses the
vertical parity test. Each has the same local limit. The sum avoids
parity-dependent embedding counts and cancels the factor 1/2 in (1).

Give each edge its own variable in Z. Each degree-k monomial in log Z
depends only on its support, by setting all other variables to zero.
Disconnected edge supports have zero coefficient since on disjoint
components Z factors and the formal log adds. Repeated edges in a
monomial are allowed. Setting all variables to t and applying t d/dt
multiplies the degree-k coefficient by k. A connected support of at most
k edges whose minimal rectangle is a by b has at least a−1 vertical
and b−1 horizontal edges (one across each cut). Thus a+b ≤ k+2.

Let W(a,b) sum these differentiated coefficients with **exact** bounding
box a by b anchored at its first row and column, over both phases.
Translation of any placement permutes the two phases. Therefore

    D(m,n) = Σ_{a≤m,b≤n} (m−a+1)(n−b+1) W(a,b).

Dividing by mn and passing to the limit in this finite sum gives
Σ W = (−1)^(k−1) M_k by (1). To avoid computing every smaller box,
set S_j = Σ_{m+n=j} D(m,n), for positive m,n. The generating function
Σ S_j u^j equals (Σ W(a,b) u^(a+b))/(1−u)^4 by the two placement
factors. Multiply by (1−u)^3 and extract degree K+2. For every k ≤ K
with k positive this gives the complete cumulative sum

    (−1)^(k−1) M_k = S_{K+2} − 3S_{K+1} + 3S_K − S_{K−1}.        (2)

The same reasoning works on periodic nearest-neighbour subgraphs of
the square grid when one averages over a full translation period.
For p phases use 2/p times the phase sum in (2) and the site-averaged
limiting measure. This observation does not give the same support bound
or computational cost for other graphs.

### Two implementations

[rectangles.cpp](verification/rectangles.cpp) processes vertices in
row or column order. A mask records chosen edges crossing from processed
to unprocessed vertices. Each polynomial counts partial choices satisfying
all processed vertices, with one power of t per chosen edge. Initially
only the empty choice exists. At v, keep the bits disjoint from v in
order, remove incoming bits, append possible outgoing bits. For each
carried mask, inserting zero incoming bits gives the old index. Setting
incoming positions to one before increment and clearing them afterwards
implements the binary carry past those positions. Sum the old polynomial
and the single-incoming alternatives if no outgoing is chosen. For each
single outgoing choice shift only the zero-incoming polynomial by one.
All other choices violate the matching constraint. Conflicts at a future
endpoint are rejected when it is processed. The final empty mask thus
gives exactly Z modulo t^(K+1).

A column sweep cuts at most m horizontal edges plus one vertical. A row
sweep cuts at most ceil(n/2)+1 vertical edges (two alternating segments)
plus one horizontal. Choosing by n ≤ 2m bounds the cut by (K+2)/3 + O(1),
with an explicit guard before allocating. For bounded word cost, this
gives O(K^4 2^(K/3)) ring operations and O(K 2^(K/3)) words over the four
diagonals. For larger K one must account for increasing word size.

Writing z_j for Z coefficients, d_k = k z_k − Σ_{j=1}^{k−1} z_j d_{k−j}
follows from Z D_single = t Z′ and z_0 = 1. There is no division.
All arithmetic through (2), including sign reversal, is valid modulo
2^128 using unsigned arithmetic. Intermediate wraparound is intentional.
Only the final residue is lifted, uniquely because 0 ≤ M_k ≤ 8^k ≤ 2^126
for K ≤ 42. The constant moment is 1 separately.

[packed.py](verification/packed.py) instead keeps occupied future
vertices, rejecting conflicts immediately. The empty state after each
line yields the free-boundary prefix. A partial choice of k dimers is
a subset of the strip edges, uniquely determined by that subset at a
fixed step. With E = floor(3mn/2) for the whole strip, each coefficient
is at most binomial(E,min(K,floor(E/2))). Choosing a binary digit width
strictly covering this bound permits exact packed addition and shifts
with truncation above K. Python integers then compute Newton sums of
the positive roots squared (the coefficients of Z are their elementary
symmetric functions). Explicit subtraction of all smaller rectangles
in lexicographic order recovers W with sign (−1)^(k−1). The checker
tests zero below the minimum order and sums these weights directly.
It shares the connected-support argument with (2), but uses neither the
diagonal formula nor modular lifting.

## Sharp bounds with the supplied moments

Let K = 2d. This is standard Gauss–Radau theory, included to specify
exactly which optimisation problem is solved. For e = 0 or 8 take the
monic degree-d polynomial p orthogonal to lower degrees under |x−e|dν.
The measure has infinite support. Indeed the vectors A^j δ_root are
linearly independent by looking at a vertex of maximal distance j on
a horizontal ray, so no nonzero polynomial of A annihilates δ_root.
Squaring the variable and removing one point still leaves infinite
support. Thus the weighted Gram matrix is positive definite. The signed
matrix in [radau.py](radau.py) differs by a minus sign for e = 8.
Moments through 2d suffice for the system. There are d distinct roots
inside (0,8), since otherwise the product of just the interior sign-change
factors has smaller degree and its product with p has one sign and
nonzero integral under the weighted measure.

Put H = (x−e)p. Interpolate at its d+1 simple roots by ordinary Lagrange
interpolation and integrate the basis to obtain weights. Every polynomial
of degree at most 2d divides by H with quotient of degree at most d−1.
The quotient times H integrates to zero, so the rule is exact through
2d. Integrating the square of each Lagrange basis polynomial proves each
weight positive, and they sum to 1. This discrete probability measure
ν_e matches every input moment. Applying the Hermite sign argument above
at these nodes bounds every compatible probability measure on [0,8] by

    ∫ f dν_0 ≤ ∫ f dν ≤ ∫ f dν_8.

Both extremes are attained in this class by construction. The discrete
extremisers need not be matching measures. Any improvement beyond these
extremes requires information beyond the given moments and support.
The argument also applies to log(1+tx)/2 for any fixed positive t.

### Evaluating the two extremes without numerical roots

The monic relation H = 0 on the discrete support determines all higher
moments of ν_e recursively from its first d+1 moments. These are auxiliary
quadrature moments only. Check agreement with the inputs through K.
For y = (x−4)/4 = cos θ, 1+x = 4 |1+exp(iθ)/2|². Expand both logarithms
using log 2 = −log(1−1/2) and the real part of the absolutely convergent
series for log(1+exp(iθ)/2). This gives

    f(x) = Σ_{j≥1} [1 + (−1)^(j+1) T_j(y)] / (j 2^j).

Every summand is between 0 and 2/(j 2^j). The tail after L = 84 is in
[0, 2/((L+1)2^L)] uniformly. To integrate exactly use P_j = 2^(j+1) T_j(y),
with P_0 = 2, P_1 = x−4, P_{j+1} = (x−4)P_j − 4P_{j−1}. The multiplier of
P_j is (−1)^(j+1)/(2j 4^j). Take the lower partial sum at 0 and the upper
sum including the tail bound at 8, then floor and ceil on the 10^−20 grid.
The code verifies that even the other ends of both tail intervals stay
in the same rounding bins. The separate cardinal-polynomial audit at
K = 42 uses nodes rounded to 10^−14 and recovers those same outward bins.
