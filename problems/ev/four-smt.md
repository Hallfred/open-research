# A second arithmetic check of the four-entry bound

Local computer-assisted proof audit · 19 December 2026

The [original proof](four.md) uses isl for projection and set difference.
[The second checker](verification/four_smt.py) builds integer difference
constraints in Python and asks Z3 about the existence of counterexamples.
It imports neither isl nor the first checker nor the forward sweep.
It shares the pair theorem, the compression argument and the same
[104 example fleets](verification/four_fleets.json).

**Outcome.** Both arithmetic routes support M(4) = 7. A
[subset of 40 examples](verification/four_subset.json) also suffices
for a proof that omits the case split on whether the first decision
exceeds, equals or falls below its lead. No upper deadline cutoff is
imposed. This remains a candidate proof pending independent review.

## Which cases must be covered?

Write the target in increasing order as (a,D),(b,E),(c,F),(d,L).
Use the shortest horizon L+2 by [horizon transfer](inverse.md#changing-the-exact-horizon-for-a-general-list).
As in [the first reduction](four.md#1-reduce-to-seven-jobs-at-the-shortest-horizon),
slot-1 removal handles a = 1 and simultaneous adjustment handles
E = D+1. Keep **all** remaining targets with

    2 ≤ a < b < c < d,    D+2 ≤ E < F < L,

and each index less than its own deadline. In particular a < D
replaces 2a < D in the original cover.

Assume six jobs are insufficient. Keep one witness pair for each
of the final three entries. If the three pairs share any row, their
union has at most five rows and still contains a terminal partner.
The [demand adjustment lemma](compression.md#adjusting-the-demand-at-the-first-deadline)
then supplies a sixth row at D, a contradiction. So label the selected
early rows by E,F,L and their respective partners by h,i,L+2.
Add the adjusted row at D. There are now seven nonfull rows.
An alternative exact partner of any selected suffix row would allow
one to repeat the same argument with a union of size at most five.
This remains true if the first adjusted row had used the displaced
partner, since the first demand can be adjusted again.

The new premise checks all seven rows, including exact attainment at
D. It leaves both orientations of the final pair free. Requiring a
first witness is justified by adjustment. Leaving the orientation
free avoids a symmetry reduction. These choices differ from the isl
premise, so the two replays need not process identical sets.

For ordered rows (H,x),(J,y), eligibility means J ≥ H+2 and
2 ≤ y ≤ J−2. For an eligible pair the test for index at most t is

    2−t ≤ y−x ≤ J−H+t−2,       t ≥ 1.

This follows by bounding both nonconstant terms of the pair rule.
The checker applies the test at each prescribed index to detect
witnesses, and at one less to forbid stronger events. Every eligible
early deadline must be at most L. Once it passes a listed deadline
its minimum index must reach the next listed index. These conditions
express exactly that every raw event is dominated. At each suffix
row the specified partner must attain the index and every other
eligible partner must miss it.

## Building a sufficient family

For each seed, compute the minimum pair index at each deadline directly
from demand differences and remove dominated entries. Choose an early
witness for each of the four remaining deadlines. Each additional
deadline keeps its signed offset from a nearest listed deadline,
breaking ties toward the earlier one. The four target deadlines are
variables. Denote the resulting row deadlines by Hᵢ.

The seed supplies branches of inequalities as in the
[original construction](four.md#3-sufficient-families-from-concrete-examples).
For instance an eligible pair reaching at least t requires either
y−x ≤ 2−t or x−y ≤ 2−t−(J−H). Select the side followed by the
seed. For an exact witness also require eligibility and both sides
of the at-most band. An ineligible pair may keep its short deadline
gap or an extreme later demand. Impose nonfull row bounds.

All constraints on the new demands have the form

    xⱼ ≤ xᵢ + w,

where w is an affine form in the eight target coordinates with
integer coefficients. Node −1 denotes zero. The remaining constraints
are inequalities on those coordinates alone. The seed supplies no
bound on the magnitude of any coordinate.

### Removing a variable

An incoming edge i → v of weight p gives an upper bound xᵢ+p.
An outgoing edge v → j of weight q gives a lower bound xⱼ−q.
For each such pair insert i → j of weight p+q. For i = j this just
requires p+q ≥ 0. Exactly when all the comparisons hold, the largest
lower bound does not exceed the smallest upper bound. Both are
integers, so no rounding is needed.

Opposite edges of weights p and −p force xᵥ = xᵢ+p. It suffices to
compare all other bounds with this fixed value. This shortcut reduced
the 104 families from 74,300 to 5,440 final scalar inequalities in
the local replay. Both elimination variants gave the same coverage
verdict. Each row starts with finite upper and lower bounds relative
to zero. Elimination preserves boundedness of the remaining demands.

### Checking the reconstruction and coverage

Record upper bounds when removing each variable. Work backwards and
set each demand to the minimum of its recorded upper bounds. Each
step is a total integer expression in already reconstructed values.
The SMT encoding constrains the new value to be at most each option
and equal to at least one. There is always an option. Thus this check
does not rely on an existential reconstruction that might fail to
exist for some inputs.

For every family, the replay first checks that its projected region
with reconstruction is nonempty. Next it asks whether **any** such
reconstruction fails the direct seven-row check above, adapted to
the smaller fleet without partner uniqueness. All 104 queries for
failure were unsatisfiable. In particular the row witnessing the
last entry forces a deadline at L+2. The default unit tests additionally
reconstruct demands at the seed points and check the resulting
requirements against the forward sweep.

Finally the seven-row premise alone must be satisfiable. Adding the
negation of every projected family must make it unsatisfiable. This
is the coverage claim. All queries use quantifier-free linear integer
arithmetic. Unknown answers, errors and unexpected status sequences
fail replay. Neither a solver proof trace nor a formal verification
of the solver itself is supplied.

## Reduction and controls

[The reduction experiment](experiments/reduce_four.py) considered the
104 families in file order. It removed a family whenever the remainder
still covered the premise. Zero-based indices of the 40 survivors are
stored separately. The original data remain unchanged.

The fixed Z3 replay checks the reduced cover, then omits each survivor
in turn. Each omission admits a point outside the other 39 families
under the seven-row premise. This proves inclusion-minimality for
this selection and encoding. It says nothing about smaller covers
using other families. A gap in a cover also does not prove that its
target needs seven jobs at L+2.

The reduced isl replay uses the original seven-row constraints with
a < D in place of 2a < D. It verifies the same selected seeds using
its own projection and traversal. Its empty remainder supplies a
second route for the enlarged target domain.

## Reproduce

From the repository root run `CHECK_FOUR_SMT=1 bash verify-ev.sh`
with the Z3 command on PATH or set `Z3` to its executable path.
This requires no Python solver package. The default tests work
without either solver. From problems/ev run
`python3 -B -m verification.four_cover --reduced` with libisl for
the reduced isl check. To repeat discovery run
`python3 -B -m experiments.reduce_four` with Z3 from the same
directory. Discovery writes its result to standard output only.
