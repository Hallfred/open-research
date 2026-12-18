# When the first decision equals its lead

Candidate theorem · 19 December 2026

Use the [inverse problem](inverse.md) with the exact last deadline T.
Write each entry as (t,D) with lead D−t. The list has q ≥ 3 entries,
starts at (k,d) with d = 2k and k ≥ 2, and both coordinates increase
strictly. Write L for the final listed deadline. Call the entries at
D ≥ d+2 the tail. It is nonempty. A possible entry at d+1 is separate.

## Classification

Apply the following tests **in order**. In each construction include
one early job at every listed deadline. All job descriptions specify
energy demand in kWh, with the same 0 or 1 kW hourly model as before.

1. **Separated partner.** The second entry is (k+1,E) with E ≥ d+2,
   and every subsequent lead is 1. The minimum is q+1. Use demand 1
   except at E, where the demand is E−k−1. Add (T,T−2).
2. **Two orientations.** The tail has zero or more leads of 2 followed
   by zero or more leads of 1. Deadlines of lead 2 in the tail span
   at most one hour. If d+1 is listed, the only possible tail deadline
   of lead 2 is d+2. The minimum is q+1. Use each entry's lead as
   its demand and add (T,T−2).
3. **Clustered partners.** All leads are nonincreasing. All tail leads
   are identical except for a possible drop at L. Use the
   [clustered construction](inverse.md#minimum-and-construction).
   Without a drop within the tail the minimum is q+1. With a drop
   it is q+2 for T = L+2 and q+3 otherwise.
4. Otherwise the list is impossible.

These tests take linear time in the list length in [inverse.py](inverse.py).
The order matters. At T = 12 the list (2,4),(4,6),(5,7),(7,8) passes
tests 2 and 3. Test 2 uses five cars. Constructing the drop with two
distinct terminal partners and a full horizon job would use seven.

## Proof

Use [equations (1) and (2)](inverse.md#notation-and-the-two-restrictions-on-later-jobs).
Complement all nonfull jobs if needed so the first early witness has
demand a ≤ k. For every interior row with deadline H ≥ d+2, demand b
and idle count v, retention forces

    v ≤ k+2−a    or    b ≤ a+2−k.

Let B consist of all these interior rows. It includes a partner
for L at some H ≥ L+2.

### When a = k

Each B row has either demand 2 or idle count 2. Complement again if
necessary so one partner for L has idle count 2. Every tail witness
can pair with this partner. If its early row has idle count 1 or 2,
the resulting index is at most 2, which contradicts retention of the
first entry. Thus its early demand is 1 or 2. With the chosen partner
the index is D minus that demand. Any other eligible partner either
does the same or has demand 2 and gives index at most 2. The latter
is excluded. Hence tail demands equal tail leads.

Two tail rows of demand 2 cannot be separated by two slots or more,
since they would produce index 2. Nor can a demand-1 row precede
a demand-2 row in the tail, since strict index increase would give
a gap of at least two and the pair would yield index 1.

If d+1 is listed, an eligible demand-2 row at or beyond d+3 would
give a further contradiction. For the early witness at d+1 of demand
c, that row gives index c and the chosen terminal partner gives
index d+1−c. At least one is at most k because d+1 = 2k+1.

This proves necessity of test 2 in this orientation. Its construction
works because the terminal partner gives all desired indices. A tail
row of demand 2 can also act as a partner for the first job, giving
exactly k. It cannot pair with a listed d+1 or another earlier tail
row under the stated restrictions. Remaining tail rows have demand 1.
The first two possible deadlines d and d+1 cannot pair. The lower
bound q+1 is attained.

### When a < k

All rows in B now have v ≤ k+1. Suppose two such rows have deadlines
E and H ≥ E+2, with idle counts u and v. Their index is

    max(1, 2+u−v, 2+v−u−(H−E)).

The last term is at most k−1. The index must be above k because
the first entry survives. This forces u = k+1 and v = 2, with index
exactly k+1.

If any such pair exists, choose the **latest** possible E. The event
(k+1,E) must be retained. All raw events after d have index at least
k+1, and an event with index k+1 after E would have to come from
another such pair or a noninterior early row. For the latter, demand
1 gives index D+1−v ≥ D−k > k+1 for D > E ≥ 2k+2, and idle count 1
gives index at most k. Therefore this is the second listed entry.
Every later listed early row must have demand 1, since an interior
row with an eligible partner would contradict maximality of E.
Every partner at H ≥ E+2 has idle count 2 by pairing with the row
at E. Hence every lead after E is 1. Conversely test 1's construction
gives index k at d from the row at E, k+1 at E from the terminal
partner, and lead 1 thereafter. Pairing d with T gives index d−1 ≥ k.

If no such pair exists, B lies in two consecutive deadlines. Every
tail early witness has demand 1 as before. Its lead is the maximum
eligible v−1. All but the last see the entire cluster, since its
earliest deadline is at least L+1. A listed d+1 sees the whole cluster
too. For its demand c, the term 2+c−b is at most k since c ≤ 2k and
b ≥ d+3−(k+1) = k+2. Its index must exceed k, so its lead is
c+max(v)−2, at least the first tail lead. Strict index increase
bounds this by k. Thus test 3 is necessary in this case.

The [clustered construction](inverse.md#minimum-and-construction)
still works at equality. In particular the early idle count at d
or d+1 is the desired index plus the common tail lead minus one.
The partner with largest idle count gives exactly that index.
A strict drop forces interior rows at L+1 and L+2 and, when T > L+2,
a separate horizon row. If tests 1 and 2 failed, every realization
is in this clustered case, so these lower bounds apply globally.
This completes the classification.

## Implication for four entries

**Follow-up.** The [symbolic cover](four.md) addresses the remaining
cases identified by this bounded investigation.

The [compression bound](compression.md) leaves M(4) between seven and
eight. A minimum of eight now requires a first index strictly **below**
its lead. Slot 1 is excluded by first-entry removal and M(3) = 6.
The first two deadlines must differ by at least two and T ≥ L+3.
A suffix starting at a later retained entry can also be tested against
the classification by deleting all jobs ending before that entry.
Any surviving raw event was dominated by a surviving target.

[experiments/four.py](experiments/four.py) explores the first possible
horizon T = L+3. It retains the equality case as a cross-check. It
screens targets by coordinate bounds, the two-entry restriction and
the known nonincreasing condition for a second decision above its
lead. For the last three entries it enumerates generating pairs,
rejecting any cross event stronger than allowed. By symmetry the
last early job can have demand at most half its deadline. A bit set
tracks all first demands still giving an index at least k. Each
eligible partner removes the [forbidden interval](compression.md#adjusting-the-demand-at-the-first-deadline).
A surviving bit next to an excluded bit gives an exact first demand.
Add a full row at T only if necessary.

Every minimum fleet supplies such suffix witnesses and a feasible
first demand. Selecting that union, adjusting the first demand and
possibly restoring the horizon cannot increase its size. Thus stopping
at any solution of size at most seven suffices to screen for eight.
The search is bounded. An absence at T = L+3 cannot exclude a larger
minimum at a later horizon.
