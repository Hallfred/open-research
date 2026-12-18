# Bounding the vertical correlation rate by first arrivals

In the [unit-activity plane](proof.md#quantity-and-limit), let L_n be
the sum over row n of the absolute covariances of monomer indicators
with that at (0,0). We obtain

    0.13388496 < liminf L_n^(1/n) ≤ limsup L_n^(1/n) < 0.13394938.     (1)

This calculation uses the path identity and existence of plane vacancy
ratios. It does not require cylinder data. The [proposed rate theorem](bridges.md)
identifies the limit with the exponential base τ of the even-height
cylinder excess p_H−Hh. Combining (1) with its reflection estimate gives

    0.133893 < τ < 0.13394938.

The old upper estimate was 0.15353. These are bounds on limits. In
particular one cannot substitute this smaller upper base into the
earlier [finite-height estimate](rate.md) with its original prefactor.

## A stopping rule on simple paths

Starting at v, stop with probability R_v, the vacancy ratio in the
current graph. Otherwise step to a neighbor u with unconditional
probability R_v R_u(G−v), deleting v on departure. These probabilities
sum to one by the vacancy recurrence. The chance of stopping is always
at least 1/4, so the path is finite almost surely. Equivalently, on a
finite graph one can follow the alternating path from v in independent
matchings of G and G−v. The first matching either leaves v uncovered
or covers it by vu with exactly the displayed probabilities. Conditional
on that edge the remaining matchings are independent on G−v−u and G−v.
Exchange their roles and repeat. See [prior work](literature.md) on
disagreement paths.

For a path P starting at the original root o, multiply all step
probabilities and the final stopping probability. Each internal vacancy
appears twice, the initial vacancy only once. Thus the probability of
this particular stopped path is w(P)/R_o with w(P) the squared vacancy
weight in [the correlation identity](bridges.md#identification-with-the-correlation-rate).
The formula includes stopping at o. It works directly in the plane by
the local limit of the finitely many ratios involved. For n positive
write A_n for the chance of ever reaching row n. Stopping immediately
upon first arrival is one way to end there, so

    R_o A_n/4 ≤ L_n = R_o Pr(stop on row n) ≤ R_o A_n.              (2)

In particular A_1 is positive. All paths hitting row n+1 first hit row n.

## Which vertices are known at a first arrival?

Recenter the incoming edge at (0,−1)→(0,0). Vertical edges point down
at sites with x+y even in these local coordinates. At a first arrival,
rows y≥0 are intact. Between this arrival and the first visit to y=1
the path either dips below y=0 or it consists of a signed horizontal
run r of nonzero odd length followed by one upward step. A horizontal
run cannot reverse since the path is simple.

Use memory budget b=14. Begin at the first arrival in row 1 of the
original graph with empty memory. On each subsequent arrival:

- If there was a dip or |r|+1>b, forget all previous runs.
- Otherwise prepend r to the word of recent runs and keep the longest
  prefix with total cost Σ(|r|+1) ≤ b.

A word of k runs describes **all** deletions in rows −1 through −k.
Indeed each retained run started at a first visit to its row and never
returned there after the upward step, up to the present arrival.
Their intervals are recovered by subtracting signed displacements,
starting at column zero and including both endpoints. The vertex
(0,−1) is always deleted, even for empty memory. Everything else
below the k rows may be treated as unknown. This is a statement about
the known part of a history. The true process need not be Markov on
the words.

There are 3^(b/2)=2187 words. With costs divided by two there is one
empty word, and words of positive total cost j are compositions of j
with two sign choices per part. Summing gives the stated count.

## Bounding a transition

From each word bound the probability of the next first arrival for
each allowed signed run and for a separate reset outcome. A stopped
path that never reaches that row makes no contribution. Let h_v be
the conditional probability of one of the outcomes from a prefix ending
at v, and put T_v=R_v h_v. Before arrival,

    T_v = R_v² Σ_{u adjacent to v} T_u(G−v).

For the initial vertex of the transition compute h_v directly with
one factor R_v. At first arrival use T_v=R_v for the correct outcome,
zero otherwise. Still evaluate the vacancy itself beyond that vertex.
The computation stops expanding after depth 20.

- A deleted site contributes zero. A present terminal vertex has
  vacancy between 1/3 and 1 because its parent is deleted. Before
  arrival, T_v ≤ R_v(1−R_v) ≤ 1/4. A path still waiting after 20 steps
  either dipped or took 20 horizontal steps in one direction. In both
  cases any future arrival resets memory.
- On reaching an unknown site use [0,1] for vacancy, covering absence.
  If still waiting, the path has dipped and the only outcome is reset.
  The first unknown site has height −k−1 and was reached by a downward
  edge. Its next step must be horizontal. To reach row 1 it needs at
  least k+2 upward steps separated by horizontal edges, hence at least
  2k+4 steps in total.

For a sharper bound in the last case, after any step the chance of
continuing at least one more step is at most 2/3. The chance of
continuing at least two more steps is at most 27/100. Indeed with
at most two child ratios a,b (zero for a missing child), s=a+b,

    [a(1−a)+b(1−b)]/(1+s) ≤ (s−s²/2)/(1+s) ≤ 27/100.

For the last inequality 50s²−73s+27 has negative discriminant. Thus
giving the unknown vertex its first step and using the conditional
bounds on the remaining 2k+3 steps yields

    T_v ≤ R_v(1−R_v) (2/3)(27/100)^(k+1) ≤ (27/100)^(k+1)/6.

These bounds apply uniformly to every compatible earlier path. They
avoid treating unknown sites as independently sampled vacancies.

## Arithmetic and witnesses

[The C++ recursion](verification/ascents.cpp) uses Q=2^40. Round division
by the vacancy denominator outwards, then multiply child sums by the
corresponding rounded endpoints, rounding out again. Clip each upper
bound on T to the upper bound on R and each initial probability to one.
The unknown-site bound rounds up at each multiplication. Child sums
are at most 3Q and vacancy denominators at most 4Q. Products including
rounding offsets fit under 4Q³ in unsigned 128-bit arithmetic. The
coordinate array extends to ±21, covering the depth and stored runs.
Each run outcome has its own column, with column zero reserved for reset.

Let D and U be the resulting lower and upper tables divided by Q, with
outcomes mapped to successor words. For either matrix M take the
positive integer vector v=(QM)^11 1. The [Python check](verification/ascents.py)
verifies completeness, reflection across column zero and positivity,
then uses exact integer ratios to show

    min_i (Dv)_i/v_i > 0.13388496    for the lower witness,
    max_i (Uv)_i/v_i < 0.13394938    for the upper witness.

For a witness v, let S_n be its expected value at first arrival on
row n, counting zero for paths never reaching n. We have

    (min v) A_n ≤ S_n ≤ (max v) A_n.

Conditioning on the entire path to first arrival gives S_(n+1) ≥
(min Dv/v) S_n for the lower witness, with the reverse inequality and
max Uv/v for the upper one. Iterating from S_1>0 and using (2) proves
(1). The fixed power eleven only constructs positive witnesses. No
approximation to an eigenvalue is assumed.

Run `bash verify-bridges.sh`. The tables and witnesses are regenerated
in the replay. [Small checks](verification/test_ascents.py) independently
multiply exact step probabilities in depth-eight path trees for all
27 words at budget six under three choices of older deletions. They
also test rejection of missing, duplicate and malformed rows.

With `CHECK_CORRELATION=1`, a [second implementation](verification/ascent_masks.py)
reconstructs every entry from the word alone. It follows each of the
two horizontal rays explicitly. At each position the vertical branch
either arrives immediately or dips, in which case all future hits are
resets. Thus a scalar recursion for total hit mass suffices on vertical
branches. On the two rays the separate outcomes are accumulated from
the outside in. Vacancy ratios and mass use arbitrary precision and
local masks of prior deletions, restricted to the remaining graph
ball as in the [correlation check](bridges.md#integer-recursion). The
unknown boundary is immaterial if farther away than the maximum
possible vertical displacement. The two methods share the model,
cutoff, terminal inequalities and rounding conventions.
