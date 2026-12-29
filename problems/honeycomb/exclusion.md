# When the number of loops looks Poisson but their positions do not

**Candidate result · 29 December 2026.** This note depends on the [spatial upper bounds](spatial.md). It uses the same unit-weight torus, even periods, two independent matchings and unsigned count of odd vertical winding cycles. The proof and priority need independent review.

Think of a row of counters, one per column. Start each winding loop at the first column of its occupied arc, after the empty gap, and increment the counter there. Use this rule for **every** loop with proper horizontal projection. Give a loop visiting every column any deterministic occupied mark. Write $\Xi$ for all counters, $W$ for their sum, $\nu_N=\mathbb E W$ and $\Delta_H=p_H-Hh$ for the [strip pressure correction](boundary.md).

## What the claim rules out

At height $H=16$ and width $N=10^{31}$ the proposed bounds give

| Observable | Comparator | Total variation |
|---|---|---:|
| Number of winding loops | Poisson with the actual mean | $<0.00000126$ |
| Counts by column | Any product of independent Poisson variables | $>0.99999999999$ |

This is a finite inequality conditional on the derivations, calculated from small pressure brackets. It is not a simulation. Total variation is the largest difference in probability for the same event. One can accurately predict the distribution of the sum and be almost maximally wrong about its spatial arrangement.

More generally define $d_*(H,N)$ as the infimum of the second distance over all deterministic vectors of nonnegative means, including nonuniform ones. Let $H\to\infty$, $N\ge100H$ and $N\Delta_H^2\to t\in(0,\infty]$. We propose

$$
\liminf d_*(H,N)\ \ge\ 1-e^{-6t}. \tag{1}
$$

At the same time the scalar bound with its true mean tends to zero. The right side in (1) is a lower bound. Other correlations might be detectable sooner.

## 1. Why adjacent starts are forbidden

Two cycles present in one overlay are vertex-disjoint. Each cycle missing at least one column lifts to a compact simple loop on the cylinder $\mathbb R\times(\mathbb R/H\mathbb Z)$, using horizontal and vertical unit segments. Its vertical winding is odd. It separates the two ends of the cylinder by the Jordan curve theorem, or by compactifying the two ends to points and using the nonzero winding number.

Suppose two such loops start in coincident or neighboring columns, interpreted cyclically. Translate their separate lifts by multiples of $N$ so that their minimum horizontal coordinates differ by at most one. The lifts are still disjoint. Each minimum-column vertex must use its right edge because there is no left edge in its loop and only one vertical edge available there.

From a leftmost vertex of either loop a horizontal ray to the left misses the other. The only possible obstruction is a vertex of the other loop one column to the left, in that loop's minimum column. Its compulsory right edge would hit the starting vertex. These rays at integer row heights can meet vertical unit segments only at endpoints, and any obstruction by a horizontal edge also gives a blocking vertex.

Choose the loop with larger maximum horizontal coordinate, breaking a tie either way. From a rightmost vertex its rightward ray also misses the other loop. Joining the two rays along the chosen loop connects the two ends without encountering the other separating loop, a contradiction. Distance two is attainable by neighboring disjoint zigzags.

Call a repeated mark or two neighboring marks a **conflict**. Only a loop visiting all columns could evade the argument. Such a loop has length at least $N$. The [rooted cycle tail](spatial.md) gives

$$
\Pr_{\rm real}(\text{conflict})\le \eta:=8HN\,2^{-N}. \tag{2}
$$

The exception is real. On a 4 by 4 torus, start at $(0,0)$ and $(2,0)$ respectively and repeat one upward then one rightward step four times. Both loops wind vertically once and visit every column. They are disjoint and can both be marked at zero.

## 2. The precise conflict probability in a homogeneous field

For independent Poisson counts of common mean $\theta$, no conflict means all counts are zero or one and the occupied columns form an independent set of the cycle graph. Summing its weights gives

$$
P_{\theta}(\text{no conflict})
=e^{-N\theta}\operatorname{tr}
\begin{pmatrix}1&\theta\\1&0\end{pmatrix}^{N}
=e^{-N\theta}(\lambda_+^N+\lambda_-^N),\qquad
\lambda_\pm=\frac{1\pm\sqrt{1+4\theta}}{2}.
$$

The matrix records whether the preceding site is occupied and inserts weight $\theta$ on occupying the next one. The trace closes the ring. Since $\log\lambda_+=\theta-\tfrac32\theta^2+O(\theta^3)$ and $|\lambda_-/\lambda_+|=O(\theta)$, the no-conflict probability tends to $e^{-3s/2}$ when $\theta\to0$ and $N\theta^2\to s<\infty$. For the pressure prediction $\theta=2\Delta_H$ this gives the factor six. Exclusion as a test for a Poisson process is classical. Compare [Barbour and Brown, Corollary 2.5](https://user.math.uzh.ch/barbour/pub/Barbour/BBrown_PointProcess.pdf) for a continuous hard-core model.

## 3. Why changing the intensities cannot remove this obstruction

Take any sequence of product Poisson laws with means $q_j$. It suffices to consider a subsequence on which the distances converge to a value strictly below one. If the infimum is not attained, choose laws approaching it within $1/H$ along a subsequence realizing the lower limit.

Fix $0<\varepsilon<1$. The set $B=\{j:q_j<(1-\varepsilon)2\Delta_H\}$ must have $o(N)$ elements. To see this, count only **short** loops marked in $B$, writing $Y_B$ for this number. Equivariance of their marks and §4 of the spatial note give $\mathbb E Y_B=|B|\mu_N/N\sim 2|B|\Delta_H$ whenever $B$ is nonempty. Also

$$
\operatorname{Var}Y_B\le(1+\delta)\mathbb E Y_B,\qquad \delta=336H4^{-H}.
$$

Indeed size-bias by choosing a short loop with its mark in $B$, with probability proportional to its presence probability. Restricting the indicator discrepancy in (3) of the spatial note to these labels can only reduce it. The variance argument from §5 then applies to $Y_B$.

Along any further subsequence where $|B|/N$ is bounded below, $|B|\Delta_H$ diverges. Chebyshev's inequality separates the laws by testing whether the **observed total in $B$** exceeds $(1-\varepsilon/2)2|B|\Delta_H$. The real count dominates $Y_B$. The competing count is Poisson of mean at most $(1-\varepsilon)2|B|\Delta_H$. The probability difference tends to one, contradicting the subsequence choice.

For finite $t$, thin the independent counts outside $B$ to common mean $\theta=(1-\varepsilon)2\Delta_H$ and erase those in $B$. This can only remove conflicts. Filling the erased sites with independent Poisson variables of mean $\theta$ produces the homogeneous field. The probability of introducing any conflict in this last step is at most

$$
|B|(\theta^2/2+2\theta^2)=o(1).
$$

The terms come from a double mark and the two neighboring pairs, using the second factorial moment and independence. By §2 and (2), the limiting distance is at least $1-e^{-6(1-\varepsilon)^2t}$. Let $\varepsilon$ decrease to zero. For $t=\infty$ take $\varepsilon=1/2$ and thin outside $B$ to $\theta=c/\sqrt N$ for fixed $c>0$, which is eventually possible. The same argument gives $1-e^{-3c^2/2}$. Sending $c$ to infinity proves (1).

## 4. A finite witness using only disjoint pairs

Use $H=16$, $N=10^{31}$ and the [interval](spatial.md) $[l,u]$ from §6 for $\Delta_{16}$. Define $r=4^{-H}$, $\delta=336Hr$, $\rho=337Hr$ and

$$
b=(1-4\delta-r)2Nl,\qquad U=(1+4\delta+r)2Nu,\qquad m=0.99b.
$$

The proposed bounds in §5 there give $b\le\nu_N\le U$ and $\operatorname{Var}W\le(1+\rho)U$. The mean is about $1.7371\cdot10^{16}$. Let $M=\sum_j q_j$ be the competing mean.

- **If $M\le m$**, use the event that the total exceeds $0.995b$. The sum of the two error probabilities is at most $((1+\rho)U+m)/(0.005b)^2<4.59\cdot10^{-12}$ by Chebyshev.
- **If $M>m$**, group the columns into disjoint consecutive pairs. In the real process the chance that some pair holds two or more marks is at most $\eta$. In the product law, if the pair means are $s_i$, the probability all pairs hold at most one is $e^{-M}\prod_i(1+s_i)$. Concavity of $\log(1+x)$ makes this at most $e^{-M}(1+2M/N)^{N/2}$. Using $x-\log(1+x)\ge x^2/(2(1+x))$ for $x\ge0$, this is at most $\exp(-M^2/(N+2M))\le\exp(-m^2/(N+2m))<e^{-29}$. Together with $\eta$ this is below $2.55\cdot10^{-13}$.

Either test therefore separates the laws by more than $1-10^{-11}$. Both cases allow arbitrary unequal intensities. The scalar comparison uses (A) in the spatial note.

Run `python3 problems/honeycomb/verification/test_exclusion.py` from the repository root. The script uses exact fractions and a positive Taylor sum for the exponential bound. A geometric check enumerates all 34 rooted loops with minimum column zero in a 4 by 5 open cylinder and 56 in a 6 by 4 cylinder. It tests for disjoint translates with starting offsets zero, one and two. Other checks exercise the full-projection exception and compare the independence recurrence against subsets on small rings. The final printed numbers are floating-point summaries of rational inequalities.

## 5. What is still open here?

A spatial Poisson approximation in total variation requires $N\Delta_H^2\to0$ by (1), whereas the [current sufficient condition](spatial.md) is $NH4^{-H}\Delta_H\to0$. The gap matters. The first condition only rules out the simplest conflicts. Suppression or enhancement of pairs at allowed separations could set a different scale.

## 6. A test at the first allowed separation

There is an explicit example of enhancement at separation two. Fix even $N\ge8$. Prescribe one straight zigzag on columns $(0,1)$ and a second on $(d,d+1)$ with $2\le d\le N-2$. Let $A_d$ be the count of ordered pairs of matchings containing these two loops, allowing other loops anywhere. Removing both cycles leaves two strips with free horizontal ends. Each loop has two alternating colourings, and a one-row translation interchanges the two possible column phases. Hence

$$
A_d=4[Z_{\rm open}(d-2)Z_{\rm open}(N-d-2)]^2,
\qquad Z_{\rm open}(0)=1.
$$

All $A_d$ have the same probability denominator $T(H,N)^2$. Write $k=N/2-2$. Then

$$
\frac{A_2}{A_{N/2}}
=\left[\frac{Z_{\rm open}(2k)}{Z_{\rm open}(k)^2}\right]^2
\ge (29/25)^{2H}.
$$

Indeed join two strips of $k$ columns by inserting $H$ horizontal edges, one at a time. Choose the phase of the second strip for the join. The partition function ratio after insertion is one plus the probability both endpoints were vacant. Both endpoints have degree two before insertion. The elementary bound of $1/3$ for each of their successive vacancy factors already gives enhancement $(10/9)^{2H}$.

For the displayed improvement, let $x$ be either endpoint, with its opposite endpoint possibly deleted. Each neighbor $w$ of $x$ retains another neighbor $z$ distinct from $x$. Indeed each strip has minimum degree two since $k\ge2$, and the two pending endpoints have no common neighbor by bipartiteness. After deleting $x$ and $w$, the vertex $z$ has degree at most two and vacancy probability at least $1/3$. The [vacancy recursion](boundary.md) then bounds the vacancy of $w$ after deleting $x$ by $1/(1+1/3)=3/4$. At $x$ this gives at least $1/(1+2\cdot3/4)=2/5$. Consequently the join gains at least $1+(2/5)^2=29/25$ per inserted edge. Multiplication uses successive partition function ratios and requires no independence.

Run `python3 problems/honeycomb/verification/test_zigzags.py`. For width 24 the exact ratios $A_d/A_{12}$ give the following rounded values.

| Height | Separation 2 | 3 | 4 | 5 | 6 |
|---:|---:|---:|---:|---:|---:|
| 4 | 5.24435 | 0.79934 | 1.05130 | 0.99298 | 1.00130 |
| 6 | 12.01420 | 0.71503 | 1.07722 | 0.98947 | 1.00194 |
| 8 | 27.51665 | 0.63939 | 1.10424 | 0.98598 | 1.00259 |
| 10 | 63.02235 | 0.57175 | 1.13196 | 0.98250 | 1.00324 |
| 12 | 144.34226 | 0.51127 | 1.16037 | 0.97904 | 1.00389 |

The strip calculation propagates a vector indexed by horizontal edge masks. For each vertical pair the four incoming states specify which endpoints are already occupied. Any disjoint outgoing occupation is allowed. Empty input and output permit either using or omitting the vertical edge. This gives the local matrix in order empty, first, second, both

$$
\begin{pmatrix}2&1&1&1\\1&0&1&0\\1&1&0&0\\1&0&0&0\end{pmatrix}.
$$

The disjoint pairs act on separate bits, so applying them in place takes $O(NH2^H)$ integer operations and $O(2^H+N)$ integers of storage. Check the empty mask at both ends. An independent vertex-deletion calculation on small residual tori tests the result and all allowed parities of $d$. The oscillation in the table is a finite observation.

**Interpretation.** The 144-fold enhancement compares two arrangements of prescribed shapes, each potentially extremely rare. It gives no such factor for arbitrary winding loops. The next question is whether the aggregate probability of two marks at distance two still shows an exponential enhancement after summing over the shapes of both loops. That would change which spatial observations are most informative.
