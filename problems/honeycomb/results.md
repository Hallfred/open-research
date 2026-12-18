# Honeycomb entropy results · 2026-12-18

All intervals are closed with exact terminating decimal endpoints.
K counts moments of x = z² through order K, including M_0 = 1, so the
largest adjacency power is 2K. The target is dimensionless entropy per
honeycomb vertex in natural-log units at both activities one.

| Evidence | K | Lower | Upper |
|---|---:|---:|---:|
| [ACH hex row](literature.md), quoted rigorous interval | 24 | 0.58170036482 | 0.58170036794 |
| Local Radau calculation using only ACH data | 24 | 0.58170036533245536099 | 0.58170036753423955054 |
| Original local Hermite candidate | 28 | 0.581700366325667 | 0.581700366439874 |
| Local Radau comparison | 28 | 0.58170036632566729606 | 0.58170036643987306099 |
| Prior local candidate with support [0,8] | 42 | 0.58170036637956762867 | 0.58170036637957172886 |
| Radau with support [0,7.78] | 42 | 0.58170036637956762867 | 0.58170036637957153690 |
| Radau with support [0,8] | 48 | 0.58170036637956954093 | 0.58170036637956959396 |
| **Current candidate with support [0,7.78]** | **48** | **0.58170036637956954093** | **0.58170036637956959149** |

The last width is exactly 5056/10^20, about 81.1 times smaller than
the prior 410019/10^20 and 61.7 million times smaller than ACH's
quoted interval. The [base proof](proof.md) shows why the Radau rules
attain both extremes over probability measures with the specified
support and moments. Outward rounding adds less than 2/10^20 to each
spread. At K=28 both extremes round out to the original 15-place bins.

The [extension](extension.md) derives the additional moments and gives
a candidate bound **7.753126 < ρ² ≤ 7.78** for the adjacency norm ρ
of the honeycomb self-avoiding path tree. It proves a relative error
bound for replacing self-avoidance by finite memory on transitive graphs.
Using 7.78 instead of 8 reduces the K=48 width by 247/5303 (about 4.7%).
Both K=48 intervals imply **0.581700366379570** to 15 decimal places.
This is consistent with the uncertainty reported by
[Li, Liu and Wang](literature.md), though their central value lies below
the new lower endpoint.

## Evidence and reproduction

From the repository root, run `bash verify.sh`. The existing CI job runs
the same command. The default checks cover the following calculations.

1. The original [walk count](moments.cpp) through K = 28, compared with
   [moments.txt](moments.txt), and [run.py](run.py) against
   [expected.json](expected.json), including its published prefix check.
2. A fresh [finite-box expansion](verification/rectangles.cpp) at K = 42,
   compared entry by entry with the original data plus
   [the 14 additional integers](moments-29-42.txt). It also checks counts
   2, 18, 148 and 2679 on 1×2, 2×3, 2×5 and 4×4 in both sweep directions.
3. [Exact quadrature](radau.py) against [separate references](expected-radau.txt)
   for K = 24, 28 and 42. [Direct Hermite integration](verification/hermite.py)
   checks the original and extended rounding independently of that solve.
4. [Python strip expansion](verification/packed.py) through K = 28 and
   [small cases](verification/test_audit.py) including edge-subset counts,
   both phases, a known three-atom measure and invalid inputs.
5. A [symmetry-reduced walk count](verification/symmetric_walks.cpp)
   through K = 32 and a [cached walk count](verification/cached_walks.cpp)
   through K = 36. Run `WALK_ORDER=42 bash verify.sh` for the full check.
6. [Strip enumeration](verification/strips.cpp) through K=48 modulo 2^64,
   followed by [unique lifting](verification/lift.py) and comparison with
   the regenerated prefix and [six further integers](moments-43-48.txt).
7. [Spectral inequalities](support.py), the [new replay](extended.py)
   against [its own reference](expected-extended.txt), and direct
   Hermite checks of all three distinct K=48 endpoints before rounding.

For the full Python box check run
`python3 problems/honeycomb/verification/packed.py 42` (about 97 s locally).
It agreed on all 43 integers. The two box implementations share the
connected-support argument. The cached walk enumeration agreed through
K=42 in a separate run (92 s for the count), independent of both box
expansions. Both endpoint implementations
share the matching-measure identity and interpolation sign theorem.

The integers M_29 through M_42 came from compiling `verification/rectangles.cpp`
with `g++ -O3 -std=c++20 -DORDER=42` and retaining lines 30–43 after
checking the prefix. SHA-256 of the extension is
`88890ec49f4ff952ef4dd6f0c421342e979e7160e8bb76adaa1352d00c87a0c1`.
The six new integers came from the last six lines of the order-48 strip
calculation after lifting and checking the entire prefix. SHA-256 is
`a7e7e0cec8f9c5ce7e666ae26b5f652b106045dee4f67b4c877371561dfa6aef`.
A separate build of the original rectangle enumeration matched all 49
residues (74 s for the count). Use `CHECK_RECTANGLES=1 bash verify.sh`
to include that comparison. Orders 43–48 still share the same finite-box
argument and residue lifting. Walk replication stops at 42.

References are regression fixtures. Correctness rests on the derivations
and implementations. All local results remain candidates for independent
review. No exact value, external acceptance, submission or novelty is claimed.
