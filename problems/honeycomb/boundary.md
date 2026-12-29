# Boundary memory and winding loops

**Working derivation · 29 December 2026.** A question about the full table of end conditions on an open strip, separate from the [entropy interval](results.md). AI-assisted derivation and local checks. Independent review and priority remain open.

## Which table?

Take the [brick-wall model](proof.md) in zero-based coordinates, with even horizontal period $N\ge4$. Give horizontal and vertical dimers weights $u,v>0$, respectively, and every monomer weight one. The existing benchmark uses $u=v=1$. Use natural logarithms. Write $T(H,N)$ for the matching partition function on an even $H$ by $N$ torus, $H\ge4$.

An incoming or outgoing vertical boundary condition is a mask on $N/2$ sites. For masks $I,J$ let

$$
A[I,J]=v^{(|I|+|J|)/2} Z_u(C_N-I_{\rm odd}-J_{\rm even}),
$$

where $Z_u$ counts horizontal matchings after the reserved vertices are removed. Odd and even sites are each indexed in increasing order. Vertical weights are split equally between incident rows, including half weights at the exposed ends. The next row uses $A^\top$. This extends the [unit-weight row trace](filtered/README.md). Set $M=AA^\top$. Write $\lambda_i$ for its eigenvalues in decreasing order and $R_L$ for the alternating product of $L$ factors starting with $A$. For every integer $L\ge2$, including odd $L$,

$$
R_L R_L^\top=M^L,\quad \|R_L\|_F^2=T(2L,N)=\operatorname{tr} M^L,
\quad \|R_L\|_{\rm op}^2=\lambda_1^L.
$$

The first identity follows by writing out the reversed factors. For the trace, sum over all seam masks in a closed sequence. Every vertical dimer is counted at both ends, hence receives the correct weight.

Put $x_i=\lambda_i/\lambda_1$, $F_N(L)=\log\sum_i x_i^L$ and $q_i=x_i^L e^{-F_N(L)}$. The $q_i$ are the squared singular values of the Frobenius-normalized response. Truncated SVD gives

$$
E_r^2:=\min_{\operatorname{rank}B\le r}
\frac{\|R_L-B\|_F^2}{\|R_L\|_F^2}
=1-\sum_{i\le r}q_i.
$$

This weights the squared table entries. A rare boundary condition may still have a large relative error. A low-rank matrix can require exponentially long vectors, and the identity gives no bound on the error after further contractions.

## A finite certificate from the two-sheeted cover

Sample two independent matchings with probabilities proportional to their weights on the $2L$ by $N$ torus. Count the simple cycle components of their overlay whose vertical winding is odd, without signs. Call this number $W$. The [project's projection argument](winding.md) applies unchanged with weights. After projection every double edge and isolated vertex has one lift, every nonempty path has two. Every simple cycle is even by bipartiteness. Its two lifts in the trivial cover survive the vertical twist exactly when it crosses the seam evenly. Each lift retains the product of the projected weights. See [Csikvári, Lemma 4.2](https://arxiv.org/abs/1406.0766).

Thus the same ratio measures a physical event and a spectral quantity.

$$
\Pr(W=0)=\frac{T(4L,N)}{T(2L,N)^2}=\sum_i q_i^2
=\exp(F_N(2L)-2F_N(L)).
$$

Write $P=\Pr(W>0)$. Since $q_1^2\le\sum_iq_i^2\le q_1$,

$$
1-\sqrt{1-P}\ \le\ E_1^2\ \le P.
$$

More precisely, $0\le 2E_1^2-P=E_1^4+\sum_{i>1}q_i^2\le2E_1^4$. A small certified winding probability therefore gives a quantitative approximation error without an eigensolver. The zero probability alone does not determine the number of loops.

## Exact replay

From the repository root run `python3 problems/honeycomb/verification/test_boundary.py` with the standard library. This compares row products with vertex deletion on the full graph. The last two test cases use unequal weights to expose missing half factors.

| Width $N$ | Depth $L$ | $T(2L,N)$ | $T(4L,N)$ at unit activities |
|---:|---:|---:|---:|
| 4 | 2 | 11,208 | 125,522,208 |
| 4 | 3 | 1,185,888 | 1,406,309,006,208 |
| 6 | 2 | 1,158,280 | 1,340,655,988,448 |

A separate enumeration on the four-by-four torus counts candidate odd cycles. For each disjoint set of $k$ specified cycles, the number of ordered pairs containing them is $2^k Z(G-\bigcup C)^2$ at unit weights. Each cycle uses at least eight vertices. Inclusion-exclusion gives **125,522,208**, **97,024** and **32** ordered pairs with zero, one and two odd cycles. Their sum is $11208^2$.
