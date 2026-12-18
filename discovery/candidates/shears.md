# 3 · Does faster switching give diminishing returns in random shear flow?

**Independent conjecture, 18 December 2026.** At each discrete step apply
one of the matrices

    A = [[1,1],[0,1]],   B = [[1,0],[1,1]].

Start uniformly and switch matrices with probability q independently
at each subsequent step. For the top Lyapunov exponent λ(q) in natural
logs per step, certify λ''(q) < 0 throughout [1/4,3/4], or exhibit a
certified violation. Also test λ' > 0 there. The proposed output is a
parameter interval theorem for a stretching model, with a reusable
error bound for derivatives. The endpoint limits of rare switching and
deterministic alternation are separate questions.

[Sturman and Thiffeault](https://arxiv.org/pdf/1706.03398) bound exponents
for two shears using cones and runs, with independent equal choices in
the basic model. That is q = 1/2. [Jurga and Morris](https://arxiv.org/abs/1901.10944)
give effective estimates for positive 2 × 2 matrices. Our generators
have zeros and arbitrarily long repeated runs. [Protasov and Jungers](https://arxiv.org/abs/1201.3218)
are a relevant comparison for general cone bounds. The shape of the
switching response is the proposed distinction. Look for equivalent
statements about continuants with geometric digits and the Stern sequence.

## Reduction and numerical risk

Apply the product to (1,1). Its maximum coordinate is the induced
infinity norm of the nonnegative matrix product. After any step the
coordinate just increased is dominant. Write x in [0,1] for the ratio
of the smaller to the larger coordinate. Every following step multiplies
the norm by 1+x. The next ratio is

    F₀(x) = x/(1+x)     on repeating,    F₁(x) = 1/(1+x) on switching.

Thus λ is the limit of f_n(q) = E log(1+x_n), starting at x₀ = 1
as a convenient boundary choice. To justify this, either two-step map
whose first move switches has absolute derivative 1/(2+x)² ≤ 1/4.
Otherwise it is at most 1. Two coupled initial states therefore contract
in expected distance by at most c = 1−3q/4 ≤ 13/16 every two steps.
Discarding the first random step and using the same last n maps gives
|f_{n+1}−f_n| ≤ c^floor(n/2), also for the expectation of the absolute
coupled difference. This proves convergence independent of initialization.
Cesàro averaging log increments gives the expected log growth rate,
which agrees with the almost sure exponent by stationary ergodicity,
subadditivity and the bounded growth per step.

A bound on values alone cannot justify differentiating. For a word of
length m = n+1 with k switches its probability w is q^k (1−q)^(m−k).
On our interval |w'| ≤ 4m w and |w''| ≤ 16m(m−1) w by differentiating
individual factors. Apply these bounds to the **coupled differences**
above. The tail bound for the second derivative after f_N is

    sum over n ≥ N of 16(n+1)n (13/16)^floor(n/2).

This summable bound justifies termwise differentiation. It is too
conservative for direct word enumeration at the required depth.

## Screen and proposed implementation

[screen.py](../tools/screen.py) enumerates binary words with integer
ratio updates, then uses floating-point logs and differentiated weights.

| q | f₈'' | f₁₆'' |
|---:|---:|---:|
| 0.25 | −1.56909 | −1.88576 |
| 0.50 | −0.58439 | −0.58996 |
| 0.75 | −0.27032 | −0.27056 |

These are empirical signs at three points. Even at q = 1/4 the depth
dependence is visible. There is no derivative certificate here.

Propagate the function log(1+x) by P = (1−q)C₀ + q C₁ where Cᵢ is
composition with Fᵢ. Carry the first two q derivatives using P' = C₁−C₀.
Approximate in x by piecewise polynomials and in q by Bernstein polynomials
on short intervals. Bound **each** residual on the whole rectangle by
interval arithmetic after clearing positive denominators. Propagate
supremum errors via the triangular derivative recursion using norms
1 and 2 for P and P'. Add the analytic tail, with outward rounding.
Test against direct matrix words through depth eight, and against the
known q = 0 and 1 growth rates 0 and log((1+√5)/2). Those endpoint
tests concern growth only.

Budget 3–5 person-days, 2 CPU-hours, 2 GiB for a first interval around
1/2. If residual growth prevents the sign test, report a validated local
derivative interval or improve the contraction estimate before expanding.
