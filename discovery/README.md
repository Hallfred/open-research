# Ten research opportunities · 18 December 2026

**First choice — advance notice for electric vehicle charging.** A small
example separates an offline offer from what a controller can actually
deliver. There is a candidate solution for two cars, and a testable
conjecture for any number with two deadlines. A counterexample would be
valuable. For a physics project choose the jamming comparison. For a
methods project choose the shear response.

Each question below was formulated for this survey from specialist
papers. The proposed extensions may have precedents. The links give
models, derivations, prior work, checks, intermediate results, risks and
pilot budgets. No rank is a claim of novelty or a recommendation to
begin a large run.

| Rank | Area | Question | First decision | Overlap risk |
|---:|---|---|---|---|
| 1 | Energy | [How far ahead must a charging fleet see?](candidates/preview.md) | Prove or break the maximum-pair rule | Moderate |
| 2 | Statistical mechanics | [Does random arrival create more variable jamming than uniform sampling?](candidates/adsorption.md) | Separate two variance densities at range two | Lower |
| 3 | Certified numerics | [Does random shear switching have diminishing returns?](candidates/shears.md) | Certify curvature near equal switching odds | Lower |
| 4 | Discrete mathematics | [How long does a narrow grid take to reach full propagation speed?](candidates/alternatives.md#4-discrete-mathematics--delay-on-a-narrow-grid) | Compute a certified width-three delay distribution | Lower |
| 5 | Energy | [Which weather shocks set the minimum storage capacity?](candidates/alternatives.md#5-energy--which-weather-shocks-determine-storage-size) | Recover an extremal interval and shocks with a fast feasibility test | Moderate |
| 6 | Certified numerics | [Can close quadrature roots be handled as a cluster?](candidates/alternatives.md#6-certified-numerics--nearly-singular-integrals-with-two-close-roots) | Beat ordinary validated quadrature as the target approaches the panel | Moderate |
| 7 | Statistical mechanics | [How does initial bias change spin persistence?](candidates/alternatives.md#7-statistical-mechanics--bias-response-after-an-ising-quench) | Bound the quadratic response using frozen squares | Lower |
| 8 | Discrete mathematics | [Which way are greedy independent-set sizes skewed?](candidates/alternatives.md#8-discrete-mathematics--skew-of-random-greedy-independent-sets) | Derive an effective girth bound for the third cumulant | Moderate |
| 9 | Certified numerics | [What is the persistence cost of alternating thresholds?](candidates/alternatives.md#9-certified-numerics--gaussian-persistence-under-alternating-thresholds) | Bound a Gaussian operator and its spectral gap | Moderate |
| 10 | Energy and graphs | [Can uncertain line data reverse a flow response?](candidates/alternatives.md#10-energy-and-graph-theory--can-uncertain-line-data-reverse-a-flow-response) | Classify a bridge family with interval data | Moderate |

“Lower” means the nearest results inspected treat a different observable
or law. “Moderate” means active work on closely related algorithms or an
unresolved translation to another field. These are qualitative estimates
of direct overlap, with imperfect search coverage. The first choice wins
on the clarity of its falsification test and the partial result already
available. Ranks 4–10 have had a lighter screen.

## Lower-cost branches screened

**For EV scheduling, write off the one-deadline case as a research target**
and pin the exact three-car, two-deadline case as the first theorem test.
The former has the stated exchange/priority argument; the latter isolates
the conjecture's main risk, that a third job can mask a pair obstruction.
Use a backward recursion on residual-demand histograms independent of the
path-enumeration screen, and stop at the smallest counterexample or a
tractable three-car proof. This is a useful diagnostic, not yet a distinct
contribution; see [the EV candidate](candidates/preview.md).

**Pin the width-three grid delay as a lower-risk pilot, not a proven easier
publication.** In the model of [Hu and Sun](https://arxiv.org/abs/2010.12343),
let \(T_n\) be the first time columns 1 through \(n\) are blue and set
\(D_n=T_n-(n-1)\). A fully blue column forces the corresponding sites of
the next column in one step, so \(D_n\) is nonincreasing. Distance from the
initial corner gives \(D_n\ge2\); hence \(D_n\) stabilizes to an integer
random variable \(D\). The time to fill the first column is dominated by
two geometric waits with success probability \(1/4\), giving an
exponential tail bound for \(D\). This elementary limit argument does not
give the law. The pilot is to derive a truncated finite-width frontier
recursion, prove that the tail controls its omitted mass, and check it
against an independent exact recurrence on small finite strips. Hu and Sun prove
expected propagation-time bounds for finite grids, not this additive-delay
distribution. The distinction is promising but is not a novelty finding.
See [the full candidate and risks](candidates/alternatives.md#4-discrete-mathematics--delay-on-a-narrow-grid).

**Do not treat the adsorption variance comparison as an easy substitute.**
The static law looks amenable to a transfer matrix, but the dynamic
variance density still needs an infinite-strip covariance or equivalent
first-arrival argument. The exact three-rung example already defeats a
natural finite-size inequality, and general blocking-process correlation
results are a direct overlap risk. Keep the asymptotic two-law gap as a
backup question, not the cheap first pilot; see
[the candidate](candidates/adsorption.md).

**Likewise set aside the shear-curvature certificate as an easy route.**
The contraction in the note controls values, not parameter derivatives;
the proposed derivative enclosure needs substantial interval machinery,
and the short floating-point screen has visible depth dependence at
\(q=1/4\). Its signs are hypotheses only, not a cheap theorem; see
[the candidate](candidates/shears.md).

## Session record

The user requested a new-problem survey. Codex prepared the extensions,
search and small examples. See the [search record](literature/scope.md)
and [directions set aside](rejected/overlap.md). The survey is limited to
discovery. No problem was adopted, published or submitted.

Run `python3 -B discovery/tools/screen.py` from the repository root for
the exploratory calculations. Python standard library only. The charging
game uses integer schedules, the ladder uses exact fractions before
display rounding, and the shear experiment uses floating point. These
are local observations used to choose hypotheses. No independent review,
external acceptance or priority is established. The existing repository
baseline `bash verify.sh` passed locally and does not test these proposals.

Next, select one pilot. Before scaling it, repeat the nearest-paper and
public-submission checks with the precise conjecture, review the proposed
proof with a second method, and put any adopted project's code under
`problems/` with experimental search separate from replay.
