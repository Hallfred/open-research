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
| **Extended local candidate** | **42** | **0.58170036637956762867** | **0.58170036637957172886** |

The last width is exactly 410019/10^20, about 27,854 times smaller than
the original local width 114207/10^15 and 760,940 times smaller than
ACH's quoted width. The [proof](proof.md) shows why each Radau pair
encloses the two *attainable* extremes among probability measures on
[0,8] with the specified moments. Outward rounding adds less than 2/10^20
to their spread. At K = 28 both extremes round out to the original
15-place bins. Additional moments explain the large gain.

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

For the full second implementation run
`python3 problems/honeycomb/verification/packed.py 42` (about 97 s locally).
It agreed on all 43 integers. The two box implementations share the
connected-support argument. The cached walk enumeration agreed through K = 42 in a separate run
(92 s for the count), independent of both box expansions. Both endpoint implementations
share the matching-measure identity and interpolation sign theorem.

The appended integers came from compiling `verification/rectangles.cpp`
with `g++ -O3 -std=c++20 -DORDER=42` and retaining lines 30–43 after
checking the prefix. SHA-256 of the extension is
`88890ec49f4ff952ef4dd6f0c421342e979e7160e8bb76adaa1352d00c87a0c1`.
References are regression fixtures. Correctness rests on the derivations
and implementations. All local results remain candidates for independent
review. No exact value, external acceptance, submission or novelty is claimed.
