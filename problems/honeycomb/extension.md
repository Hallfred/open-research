# Higher moments and finite-memory spectral bounds

This continues the [base proof](proof.md). The graph, free boundaries,
activities and normalization are unchanged. All bounds below concern the
same measure ν of x = z², with moments M_k. See [results](results.md) for
the exact candidate endpoints and replay commands.

## 1. Recovering moments larger than the machine word

A large moment need not fit the word used in the enumeration. The following
observation uses integrality of the moments and the *old* support [0,8].
Thus the new geometric bound is independent of the lifting step.

**Lemma.** Knowing M_0 = 1 and residues of M_1 through M_K modulo B
determines all these integer moments if B > 2^(K+2).

Indeed, define P_0 = 2, P_1 = x−4 and P_{k+1} = (x−4)P_k − 4P_{k−1}.
For k ≥ 1 these polynomials are monic with integer coefficients.
Since P_k(x) = 2^(k+1)T_k((x−4)/4), their absolute values on [0,8] are
bounded by b_k = 2^(k+1). Suppose the earlier moments are known exactly.
The integral of P_k is M_k + C_k where C_k uses only those earlier
moments. Its residue r modulo B is therefore known. The only possible
integral is ((r+b_k) mod B)−b_k, since [−b_k,b_k] has length strictly
below B. Subtract C_k and proceed by induction. This proves the lemma.

[The lifting code](verification/lift.py) also checks the range at each
step. At K=48, B=2^64 exceeds 2^50 even though M_48 itself takes 137
bits. The strict inequality matters for uniqueness at the two extremes.
The same argument applies on [0,4a] for positive integer a, replacing
4 and 4 in the recurrence by 2a and a², and b_k by 2a^k. Only the
honeycomb case is used here.

## 2. Strip enumeration and checks

[The strip calculation](verification/strips.cpp) accumulates the four
diagonals of (2) in the base proof modulo 2^64. To reuse work, generate
each strip to its longest required length. For m ≤ floor((K+2)/3)
sweep columns of height m. For larger m sweep rows of width n,
omitting duplicate prefixes. Both phases are summed. After each line the
empty mask gives the free-boundary partition polynomial of that prefix,
since it excludes all edges crossing into the next line. This works even
for the last prefix, where the code still offers edges to another line.

Bit 0 selects the incoming edge along the current line. The upper bits
are edges to later lines queued in destination order, with the oldest
at the low end. Across columns there is a horizontal edge at every site.
Across rows, incoming vertical edges occur at exactly the complement of
the outgoing parity, except at the first line. Every vertex thus consumes
the low bit and, if present, the oldest across-line bit. For each pattern
q of the remaining bits, the input with zero incident dimers is indexed
by q shifted left by the number of consumed bits. With no outgoing dimer
we allow that input and each single incoming edge. With one outgoing
dimer only the free input is allowed and the polynomial is shifted by t.
The outgoing edge along the line goes into bit 0 and a new across-line
edge goes at the high end. Two simultaneous outputs are forbidden.
Missing edges have zero weight for their selected states. The last site
of a line cannot send along it. This proves the transfer by induction.

If Z(t) has coefficients z_j, put p_k = (−1)^(k−1)[t^k]tZ′/Z.
Multiplication by Z gives

    p_k = (−1)^(k−1) k z_k + Σ_{1≤i<k} (−1)^(i−1) z_i p_{k−i}.

The four diagonal weights applied to p_k produce M_k modulo B for all
1 ≤ k ≤ K. Unsigned wraparound is intended throughout. A separate run
of [rectangles.cpp](verification/rectangles.cpp) with RESIDUES_ONLY
retains the original cut-edge representation, full separate rectangles
and signed logarithmic derivative. Its output agrees before lifting.
Both methods use the same four-diagonal theorem. The earlier 128-bit
direct lift and cached walks check all entries through 42.

## 3. A convergent relaxation of the path tree

**Proposition.** In a connected vertex-transitive simple graph of bounded
degree let T be the self-avoiding path tree from one vertex. Let T_D
allow every walk in which any two visits to a vertex are separated by
more than D steps. With ρ denoting the adjacency operator norm, for
integer D ≥ 1,

    cos(π/(D+2)) ρ(T_D) ≤ ρ(T) ≤ ρ(T_D).

The second inequality is inclusion. For the first, every descendant
subtree cut off D levels below its own root embeds in T. The next D
steps are self-avoiding, and forgetting the earlier prefix can only add
possibilities. Use transitivity to move the starting vertex to the fixed
origin. The same bound applies to the forest induced by any D+1 consecutive
levels, including windows starting at a negative level with missing
levels empty.

Let w_j = sin((j+1)π/(D+2)) for j=0,…,D and zero otherwise. For any
finitely supported real vector f on T_D, multiply its level l entries by
w_{l−s} and apply the forest norm bound to each resulting vector f_s.
Sum over integer s. The diagonal sum of squared norms is ∥f∥² Σ w_j².
Every edge joins adjacent levels, so its quadratic-form contribution
is multiplied by Σ w_j w_{j+1} = cos(π/(D+2)) Σ w_j², by the sine
addition formula. Taking absolute values and then the supremum proves
the claim. Consequently the relaxed norms decrease to the true norm
with relative excess at most sec(π/(D+2))−1 for a nontrivial graph.
This argument gives a general convergence guarantee. We do not assume
the numerical upper certificate below is the exact norm of T_D.

For the root spectral measure, the top of the squared support is
ρ(T)². The upper bound is immediate. For the converse, finite rooted
balls have norms increasing to ρ(T) by the finite-support variational
principle. A top eigenvector of each connected finite ball can be taken
positive at the root. Its contribution to the root return counts of
length 2k bounds those on T from below by a fixed positive constant times
the ball norm to the power 2k. Taking 2k-th roots and then increasing
the ball proves equality.

## 4. Exact honeycomb certificate

Use the two-layer coordinates of the base proof. A step chooses one of
three axes, with signs alternating. The state is the last 17 axes, or
the entire word if shorter. For each possible next axis test *before*
truncating whether any nonempty suffix has zero alternating displacement.
This detects exactly a repeat ending at the new tip within 18 steps.
All earlier repeats have already been tested. Reversing the convention
for the first sign negates the displacement without changing the test.
Relabel the first two axes 0 and 1 and the third 2. Adjacent equal axes
would be an immediate reversal and have already been rejected. Permuting
coordinates preserves every continuation. The three first moves all have
the same one-letter state. Keeping duplicate child entries preserves
multiplicities. This constructs T_18 by the 37,640 reachable states in
[support.py](support.py), including the root.

Put L=389/50 and λ=√L. Choose a positive number y_i for each nonroot
state i. Write S_i for the sum of y over its children with multiplicity.
The sufficient inequalities are

    S_root ≤ 1,                 L y_i (1−S_i) ≥ 1   for i ≠ root.

On an edge with child of type i use 2|ab| ≤ λ y_i a² + b²/(λ y_i)
for parent and child values a,b. The total coefficient at a nonroot
vertex is λ S_i + 1/(λ y_i) ≤ λ. The root is handled by its own
inequality. Thus the norm is at most λ. This also covers arbitrary
subtrees obtained by deleting children.

For exact replay, write y_i = Y_i/H with H=10^6. Starting at zero use
230 simultaneous updates, rounding H²·50/[389(H−Σ Y_child)] up to an
integer. These iterations only construct the witness. The final pass
checks positivity, the root inequality and **every** integer product
389 Y_i (H−Σ Y_child) ≥ 50 H² on the full child lists. Neither a
convergence assumption nor floating-point estimates enter the result.

For a lower check take c = 7.753126. From the 49 moments construct
u_j = c M_{j+1} − M_{j+2} for 0 ≤ j ≤ 46. Solve for a monic degree-23
polynomial p orthogonal to lower degrees for the signed functional
given by u. Direct exact evaluation gives Σ p_i p_j u_{i+j} < 0.
This is the integral of x(c−x)p², which would be nonnegative on [0,c].
It follows that

    7.753126 < ρ(T)² ≤ 7.78.

Finally apply the earlier Radau proof with the new upper endpoint L.
The lower rule does not change. All quadrature nodes lie in [0,L],
so the original [0,8] Chebyshev tail estimate still applies. The separate
Hermite check uses 24 interior nodes rounded to multiples of 10^−14
and the independent logarithm series. It checks the K=48 endpoints for
both support choices. The lower spectral check is diagnostic, and is
not an input to the entropy enclosure.
