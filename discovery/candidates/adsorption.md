# 2 · Can fluctuations distinguish two mechanisms for jamming?

**Independent extension, 18 December 2026.** Use the free ladder
P₂ × Pₙ. Exclude any two occupied sites at original graph distance ≤ b.
Compare two laws on maximal allowed sets.

* D processes a uniform random permutation of all sites, accepting every
  legal arrival irreversibly.
* S samples uniformly among all maximal allowed sets, regardless of size
  or number of arrival orders. Maximal means no legal addition remains.

Write X for the number occupied. For b = 2 and 3, determine and rigorously
separate the two limits v = lim Var(X)/n. **Conjecture** v_D > v_S for
both b. The units are squared counts per rung. Per-site normalization
would divide by two. A useful extension is the leading difference as b
increases, taking n to infinity first. This asks how strongly repeated
preparation fluctuates even when average coverage is already known.

## Nearest work and boundary of the question

[Došlić, Puljiz, Šebek and Žubrinić, §§2–3](https://arxiv.org/pdf/2312.02747)
use this ladder and compare dynamic and equilibrium densities. Their
end shapes and static counting series are natural inputs. Static variance
may follow directly by differentiating their generating function, so it
would be a weak contribution alone. [Krapivsky](https://arxiv.org/abs/2009.08609)
studies large deviations on a line. [Penrose and Sudbury](https://arxiv.org/abs/math/0503519)
derive general blocking-process correlations and normal approximation
results. Blocking on the b-th graph power implements this exclusion.
The comparison to seek is the **two-law variance gap** beyond nearest
neighbors. Check mathematical seating literature and the authors' later
work before pursuing any claim.

## Small exact screen

[screen.py](../tools/screen.py) uses the original metric even when sites
have been deleted. For an available set U the next accepted vertex i is
uniform in U. Set V = U minus its closed b-ball. Average
1 + E[X(V)] and 1 + 2 E[X(V)] + E[X(V)²] over i. The empty set has both moments zero.
For S enumerate compatible sites in increasing order, emitting each
dominating set once. Exact rational arithmetic precedes the display.

| b | n | D variance per rung | S variance per rung |
|---:|---:|---:|---:|
| 2 | 3 | 0.0740741 | 0.0833333 |
| 2 | 4 | 0 | 0 |
| 2 | 8 | 0.0312234 | 0.0255102 |
| 2 | 16 | 0.0285035 | 0.0236571 |
| 3 | 16 | 0.0185262 | 0.0150362 |

The first row rules out a uniform finite-size inequality in the
conjectured direction. At b = 2, n = 3, the middle two sites each
produce a singleton when first. Otherwise two sites are occupied.
Under S there are two singletons and two diagonal pairs. This gives
2/27 versus 1/12. The script cross-checks both moments by all arrival
permutations and all subsets at n = 3,4. Larger values are exploratory.

## First calculation

1. For S store the last 2b columns, check exclusions when inserting a
   column and require domination before forgetting one. Mark each
   occupied site with exp(s). Check boundary masks, accessible classes,
   and simplicity and dominance of the Perron root near zero before
   taking the second derivative of its log.
2. For D mark counts in the paper's two end-shape recursions. Conditional
   on the first accepted site, the two sides have independent relative
   orders if no residual conflicts cross the break. Check this for every
   short shape. The second moment then includes twice the product of
   the side means. Solve for the extensive variance after subtracting
   the square of the mean. Cancellations of quadratic terms need proof.
3. Independently sum covariances for the infinite strip. An influence
   path of k edges needs k+1 strictly ordered priorities, so the chance
   of escaping a k-step neighborhood is bounded by Δ^k/(k+1)! with
   Δ the maximum degree of the conflict graph. Disjoint truncated
   neighborhoods give independence. Use this to control tails and
   justify passage from finite strips. The crude bound may be too
   expensive for numerical separation. Use the recurrence for precision.

Allow 3–6 person-days and up to 2 CPU-hours, 2 GiB for a first b = 2
attempt. Stop if the literature supplies the comparison or the two
methods disagree on short strips. An exact variance recurrence with a
controlled boundary error is a useful intermediate result.
