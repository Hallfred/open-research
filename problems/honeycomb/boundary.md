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


## A locality estimate uniform in both periods

Write $h$ for the plane log partition function per site and $p_H$ for the limiting log partition function per column as the even width increases at height $H$. Adding an edge of weight $w$ increases a partition function by at most a factor $1+w$, by deleting that edge from matchings containing it. Tiling rectangles with even boxes and paying for seams gives the plane limit. The analogous one-direction argument gives the strip limit. Define

$$
\Delta_H=p_H-Hh,\quad B=1+2u+v,\quad a=1-1/B,\quad b_m=(\log B)a^{m/2-1}.
$$

The vacancy ratio $r_G(z)=Z(G-z)/Z(G)$ lies in $[1/B,1]$. Splitting on the mate of $z$ gives $1/r_G(z)=1+\sum_{y\sim z}w_{zy}r_{G-z}(y)$. In log inputs, the log output has absolute derivative sum $1-r_G(z)\le a$. Rooted weighted balls agreeing through distance $d$ therefore have log ratios within $(\log B)a^d$, by induction after deleting the root.

Order vertices by independent continuous marks. Each site's negative log vacancy when deleted contributes to a telescoping sum for $\log Z$. Match the parity of uniform roots, and couple marks on the common ball. Earlier deletions preserve the comparison. For period $m$ the ball agrees with a longer even period through distance $m/2-1$. Applying this first in one direction, then the other, gives

$$
\left|\frac{\log T(H,N)}{HN}-\frac{p_H}H\right|\le b_N,\quad
\left|\frac{\log\lambda_1}{2N}-h\right|\le b_N,\quad
|\Delta_H|\le H b_H.
$$

For the middle estimate send the height to infinity at fixed width $N$ and use the row trace. Subtracting yields

$$
|F_N(L)-N\Delta_{2L}|\le 4NL b_N. \tag{1}
$$

## Finite depths with no entropy input

At unit activities [boundary.py](boundary.py) reads only the pressure brackets from [the rotation calculation](necklaces.md). Run `python3 problems/honeycomb/boundary.py`. For even $N\ge1000$ write $w_j=N^{-1}\log T(2j,N)$ and $\ell=N^{-1}\log\lambda_1$. The preceding estimate gives $|w_j-p_{2j}|<10^{-50}$ for $2\le j\le14$. The rational test uses $\log 4<2$. The ratio of two consecutive traces is a weighted average of eigenvalues. Thus

$$
w_{14}-w_{13}\le\ell\le w_{14}/14,\qquad F_N(j)/N=w_j-j\ell.
$$

For tolerance $\varepsilon$, rank one succeeds exactly when $F_N(j)\le-\log(1-\varepsilon^2)$. We compare disjoint rational intervals for this inequality and its strict reverse at the preceding depth. $F_N$ is decreasing in depth. No monotonicity in width is assumed. A return value of `None` means the brackets are inconclusive.

| Even width | Minimum depth at 1% relative Frobenius error |
|---:|---:|
| 1,000 | 4 |
| 1,000,000 | 6 |
| 1,000,000,000 | 7 |
| 1,000,000,000,000 | 9 |
| $10^{15}$ | 11 |
| $10^{18}$ | 12 |

For example depth four works for every even width from 1,000 through 8,362 and fails at every even width from 8,364 onwards. The bracket is this sharp for depths four through seven. Depth eight has a gap between the two certified ranges. This is a bound on existence of a matrix approximation, without constructing vectors of those sizes. The only imported numerical inputs are [necklace-ratios.txt](necklace-ratios.txt), reproducible via `bash verify-necklaces.sh`. The calculation uses neither the project entropy interval nor any proposed limiting rate.

## A ratio theorem for fixed positive weights

**Claim for review.** For each fixed $u,v>0$ there is $0<\tau<1$ such that the following limits hold along even periods.

$$
\frac{\Delta_{H+2}}{\Delta_H}\to\tau^2,\qquad
\Delta_H^{1/H}\to\tau,\qquad
\sqrt{\lambda_2(M_N)/\lambda_1(M_N)}\to\tau.
$$

Here $M_N$ denotes $M$ at width $N$. The first two limits take $H$ to infinity. None of these statements identifies $\tau$ with a plane covariance. That is a [separate argument](bridges.md) at unit weights.

**Strict lower estimate.** In each of the $N/2$ disjoint adjacent column pairs there is a zigzag cycle of length $2H$ ascending one period. Prescribe its vertical edges to the first matching and horizontal edges to the second. Even after excluding the corresponding events in earlier pairs, this prescribed event has probability at least $c^H$, with $c=uv/B^4$. To see this, delete the $2H$ vertices of the current pair. Earlier exclusions depend only on internal edges in the other pairs. The total weight of extensions of any remaining pair is at most $B^{4H}$ times its weight, by successively removing vertices in each matching. Each remaining pair admits the prescribed extension, of relative weight $(uv)^H$. Thus independence of the column pairs is unnecessary. From the cover formula at $H=2L$,

$$
e^{-2F_N(L)}\le\Pr(W=0)\le(1-c^H)^{N/2}.
$$

Divide the negative log by $2N$ and send $N$ to infinity at fixed $H$. We have

$$
c^H/4\le\Delta_H\le H b_H. \tag{2}
$$

**Almost log-convexity.** Set $D_j=\Delta_{2j}$. For fixed width the sequence

$$
G_N(j)=(e^{F_N(j)}-1)/N=N^{-1}\sum_{i>1}x_i^j
$$

is log-convex by Cauchy–Schwarz. Choose a fixed even integer $K$ large enough that $a^{K/2}<c^2$. At $j=L-1,L,L+1$ use the **same** width $N=KL$. Then $ND_j=O(L^2a^{L-2})$ and $j b_N/D_j=O(L a^{KL/2-1}c^{-2L-2})$ decay exponentially. By (1), $G_N(j)=D_j(1+O(e^{-\eta L}))$ uniformly on the triple for some $\eta>0$. This is where linearizing the exponential is justified.

Consequently $d_L=\log D_{L+1}-\log D_L$ satisfies $d_L\ge d_{L-1}-O(e^{-\eta L})$. Also $d_L\le0$ since $F_N(j)$ decreases with $j$ and $F_N(j)/N\to D_j$ at fixed $j$. The negative variation is summable, so the positive variation is summable by the upper bound. The successive log ratios converge to a finite limit. Cesàro averaging shows the root limit exists and the ratio tends to its square. Equation (2) puts $c\le\tau\le\sqrt a$.

**Spectral ratio.** At $j=\lfloor\sqrt N\rfloor$ the same comparison gives $G_N(j)/D_j\to1$, and likewise for $j+1$. Since

$$
G_N(j+1)/G_N(j)\le x_2\le [N G_N(j)]^{1/j},
$$

both bounds tend to $\tau^2$. This proof does not bound the error of an estimate of $\tau$ from a single finite width.

## Crossover and the spectral distribution

For $r\ge1$ fixed and $0<\varepsilon<1$ let $L_*$ be the first $L\ge2$ with $E_r\le\varepsilon$. Then

$$
\frac{L_*}{\log N}\to\frac1{2\log(1/\tau)}.
$$

Below that slope by any fixed positive fraction, (1) and the root limit imply $F_N(L)\to\infty$ and captured mass is at most $r e^{-F_N(L)}$. This also rules out every smaller depth. Above the slope $F_N(L)\to0$ and rank one suffices.

Choose integer depths and even widths tending to infinity such that $ND_L\to s\in(0,\infty)$, for instance by rounding $s/D_L$ to an even width. For fixed integer $t$, (1) and the ratio limit give $F_N(L+t)\to s\tau^{2t}$ and $F_N(2L+2t)\to0$. At depth $L+t$, the sum of squared weights beyond the first equals $q_1^2(e^{F_N(2L+2t)}-1)$, which tends to zero. Thus every fixed number of extra modes captures vanishing total weight and

$$
1-E_r(N,L+t)^2\longrightarrow e^{-s\tau^{2t}},\qquad
\Pr(W=0)\longrightarrow e^{-2s\tau^{2t}}.
$$

Sample an index $i$ with probabilities $q_i$ at depth $L$. The nonnegative integer moments $\mathbb E x_i^t=\exp(F_N(L+t)-F_N(L))$ converge to $\exp(s(\tau^{2t}-1))$. These are the moments of $\tau^{2K}$ for $K$ Poisson of mean $s$. Polynomial approximation on $[0,1]$ proves weak convergence. Since the limiting variable is positive almost surely and $L/\log N\to1/(2\log(1/\tau))$,

$$
-\log(q_i)/\log N\ \Rightarrow\ K.
$$

For noninteger $\alpha>0$ the best rank $\lfloor N^\alpha\rfloor$ therefore retains limiting squared mass $\Pr(K\le\lfloor\alpha\rfloor)$. All weights above $N^{-\alpha+\eta}$ fit and the selected mass below $N^{-\alpha-\eta}$ is at most $N^{-\eta}$. Take $\eta>0$ small enough to leave both exponents in the same interval between consecutive integers. Integer exponents require finer control.

The spectral variable samples a mode. The physical count samples two matchings. Their laws need separate proofs. A remaining question is whether $\Delta_H\sim C H^{-1/2}\tau^H$ with $0<C<\infty$. The ratio limit leaves slowly varying factors undetermined.
