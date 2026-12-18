# Computing minimum fleets with binary-encoded deadlines

Candidate algorithm · 19 December 2026

[experiments/symbolic.py](experiments/symbolic.py) searches for a
minimum fleet realizing a prescribed [retained list](inverse.md) at
exact horizon T. It handles arbitrary list lengths in principle. Its
cost grows steeply in the number q of entries. For fixed q the number
of integer operations is O(f(q) log(T+1)) for some function f, counting
coefficient and state operations. In particular, it does not enumerate
the hours or the job types. Use [inverse.py](inverse.py) for the closed
cases. The symbolic implementation is exploratory and outside replay.

## Reducing the fleet to integer constraints

Search row counts m from q+1 through the [compression bound](compression.md).
For q ≥ 3 this is 2q, or 2q−1 if the first two deadlines are adjacent.
For one or two entries only q+1 is necessary by the closed formulas.
For q = 0 the sole row at T can have any legal demand.

In a minimum fleet, label one early witness for each listed (k,d)
as row i in list order. Its deadline is fixed at d. Reserve one
more row for the horizon T. Each additional row must be a late
partner of a selected witness. Otherwise deleting it would preserve
the horizon, all targets and domination of all surviving raw events,
contradicting minimality. Thus these extra rows are interior, end
at least two slots after the first listed deadline, and can be
ordered by deadline. They can coincide in deadline with a labeled
early witness. The horizon row may be full or otherwise ineligible
as a partner. This labeling is complete for finding a minimum. A
failed search at a larger size under these restrictions alone need
not exclude a padded realization of that size.

Use variables for the m demands and m−q−1 extra deadlines, all
between zero and T. Idle counts are deadline minus demand. Impose
positive demand, nonnegative idle count, at least one idle slot in
the labeled early rows, and both counts at least two in extra rows.

Write (d,a,u) and (H,b,v) for deadline, demand and idle count of two
rows. Form two families of clauses, using [the pair rule](inverse.md#notation-and-the-two-restrictions-on-later-jobs).

1. Each labeled early row for (k,d) must have some partner with

       H ≥ d+2,   b,v ≥ 2,   2+a−b ≤ k,   2+u−v ≤ k.

   Only labeled rows later in the list, extra rows and the horizon
   row can be partners.
2. For every ordered pair with a possible early row, require at least
   one of the following alternatives.

   - H ≤ d+1, b ≤ 1 or v ≤ 1, so there is no event in this direction.
   - Some target (t,h) has h ≥ d and at least one of
     t = 1, 2+a−b ≥ t or 2+u−v ≥ t.

The second family enforces domination of all raw events. In particular,
at a listed deadline d it precludes any decision index earlier than
the listed k. Thus the first family forces equality. Both families
together are equivalent to realizing the retained list under this
labeling. No sufficiency inference is made from pairwise compatibility
of the targets.

## Solving each branch exactly

Start with the row bounds and forced alternatives. Find an integer
point. If none exists, abandon the branch. If every clause holds, the
point gives a fleet. Otherwise take a failed clause and try adding
each of its alternatives in turn. The children cover all solutions
and the clause stays satisfied on descent. This gives finite depth.

Each node uses inequalities A·x+c ≥ 0 with integer coefficients.
Divide a nonconstant row by the gcd of its coefficients, rounding
the constant **down**. This is exact because the new variable part
is integral. For matching coefficient vectors keep the smallest
constant. Discard true constant rows and reject a false one.

To remove a variable x, pair every lower bound ax+l ≥ 0 with every
upper bound −bx+h ≥ 0, a,b positive. Keep the rows free of x and add

    b l + a h ≥ 0.

These inequalities exactly test real interval overlap. If all a are
one or all b are one, at least one endpoint is integral for integer
values of the remaining variables, so overlap also gives an integer
point. Reconstruct x as the largest rounded-up lower bound. Box
constraints ensure both sides exist. The code chooses an eligible
variable with fewest bound pairs. This is the familiar exact case of
[integer projection](literature.md#inverse-problem-and-algorithms).

If no such variable remains, the fallback reads one bit of every
remaining variable together, starting at the low end. For bit vector
z, substitute x = z+2y. The new state for each inequality is

    c' = floor((c+A·z)/2).

Indeed A·y is integral. Equal vectors of new constants have identical
possible suffixes, so keep one partial assignment per state. At the
bit length of T, take y = 0 and accept exactly states with all constants
nonnegative. Explicit box constraints exclude excess bit patterns.
This derivation uses [binary automata for integer constraints](literature.md#inverse-problem-and-algorithms).

## Dependence on the input

Counts of variables, clauses, alternatives and branches are bounded
solely in q. Coefficients of variables start bounded independently of
T. The finitely many projections for fixed q keep these coefficients
bounded by a function of q. Constants have O(log(T+1)) bits for fixed q.

After j low bits, a row's state equals

    floor((c+A·p)/2^j),       0 ≤ pᵢ < 2^j,

with c the original constant entering the fallback. At each depth
it differs from floor(c/2^j) by at most the sum of the absolute
coefficients. This bounds the number of joint states at each depth
independently of T. Each state tries at most 2^(2m−q−1) bit patterns.
Even pairwise comparison to merge states would depend only on q per
level apart from integer size. This proves the stated arithmetic
bound and polynomial bit complexity for fixed q.

The branch count and projected system sizes can be large even for
moderate q. The Python prototype also uses recursion for branching
and projection. Resource exhaustion is inconclusive. A returned fleet
can be checked by the forward sweep. A negative or minimality result
requires the complete search or a separate proof. The
[comparison script](experiments/check_inverse.py) checks small cases
against witness enumeration, and both integer routines against direct
box enumeration. See [results](results.md) for coverage.
