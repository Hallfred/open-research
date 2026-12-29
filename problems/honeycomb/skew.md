# Skew periods and mixed traces for honeycomb entropy

**Candidate bound · 29 December 2026.** At unit activity, with free
boundaries, natural logarithms and normalization per vertex, the
following is a refinement of the [paired interval](paired.md).

    0.58170036637956956596236307591342461218706 <= h
                                          <= 0.58170036637956956596236307591342461230846

The width is $12140/10^{41}$, a factor of about $2137.97$ smaller than
the paired width. Both endpoints round to
$0.581700366379569565962363075913424612$ at 36 decimal places.
The exact entropy remains open. See the [literature notes](literature.md)
for other proposals reporting much higher precision.

The new inputs are 36 short-period cylinders of heights at most 22.
Their seams are displaced **horizontally when closing the vertical
period**. Each trace now measures the row eigenvalues jointly with
the action of a two-column translation. This adds six terms to each
trial polynomial while keeping the highest power of the eigenvalue
at fourteen.

Run `python3 problems/honeycomb/skew.py` from the repository root to
check all endpoint deductions from the two stored record files. Run
`bash verify-skew.sh` to regenerate the new [records](skew-ratios.txt)
and run the [tests](verification/test_skew.py). Regenerating the
original paired records is separate, via `bash verify-paired.sh`.
The additional calculation needs Python 3.10 or newer, Bash and a
C++20 compiler supporting unsigned 128-bit integers.

## 1. A torus with a shifted vertical seam

Use coordinates $(x,y)$ in the [brick wall](proof.md), with horizontal
neighbors and an upward edge for $x+y$ even. For integers $0<k<j$
set $H=2j$ and take periods $(N,0)$ and $(2k,H)$, with $N$ even.
Write $T_{j,k}(N)$ for the count. The seam from row $H-1$ reaches
row zero with horizontal displacement $-2k$.

Let $B$ be the positive semidefinite [two-row matrix](filtered/README.md)
at width $N$, and $R$ the permutation translating a vertical seam mask
by one bit, or two columns. The matrix $B$ commutes with $R$. Closing
the rows with the displaced seam instead of the identity gives
$$
 T_{j,k}(N)=\operatorname{tr}(B^j R^k).
$$
The inverse direction of translation gives the same trace by
transposition and symmetry of $B$.

Fix $N=128$ and use $c=5817/10000$ as in the paired calculation.
In a simultaneous orthonormal eigenbasis over the complex numbers
write $x_i$ for the eigenvalues of $e^{-2Nc}B$ and $e^{i\theta_i}$
for those of $R$. The count is real, so
$$
 s_{j,k}=e^{-2jNc} T_{j,k}(N)=\sum_i x_i^j\cos(k\theta_i).
$$
The positive unit Perron vector of $B$ is unique, so it is fixed by
$R$ and $\theta_1=0$ modulo $2\pi$.

## 2. Two columns at a time with exactly H mask bits

Write $f_y=\min(y,2k)$ for $0\le y<H$ and extend by
$f_{y+H}=f_y+2k$. One slice has two vertices in each row, at
$x=f_y+1,f_y+2$. Translate it horizontally by successive multiples
of two to tile the cylinder. Every vertical bond stays within a slice.
Indeed where $f_{y+1}=f_y$ the columns line up. Where
$f_{y+1}=f_y+1$, $f_y+y$ is even, so the bond goes from the right
site of row $y$ to the left site of row $y+1$. This includes the
periodic seam by the extension rule.

The matrix for a slice, $U$, has one incoming and one outgoing
horizontal mask. For each $y$ apply the [four-state gate](cylinders.md)
$C_y$ on bits $y,y+1$ modulo $H$, leaving all other bits alone. Its
matrix in the order empty, first, second, both is
$$
 \begin{pmatrix}
 2&1&1&1\\1&0&1&0\\1&1&0&0\\1&0&0&0
 \end{pmatrix}.
$$
Each gate handles the two sites of one vertical bond with incoming
and outgoing horizontal edges. On row $y$ the gate using the left
site must be applied first. This says
$$
 C_{y-1}\text{ precedes }C_y\quad\Longleftrightarrow\quad
 f_y+y\text{ is even}.
$$
The precedence graph is a cycle with both edge directions since
$k<j$, hence acyclic as a directed graph. A topological order exists.
Unordered gates act on disjoint bits and commute. The internal
horizontal edges are exactly the intermediate bits passed from the
first gate of a row to the second. This proves the factorization,
including when a vertical bond joins different local column indices of successive rows.

Every pair of external masks is feasible because their sites are
disjoint and all internal edges may be left empty. Removing an incoming
constraint by setting its bit to zero permits all prior internal choices.
Thus $U$ is positive and $U_{i0}\ge U_{ia}$ for all $i,a$. Closing
horizontally gives $T_{j,k}(N)=\operatorname{tr}(U^{N/2})$, so
$p_{j,k}=\frac12\log\rho(U)$ is the pressure per column.

The row reflection $y\mapsto 2k-y$ modulo $H$ defines a mask
permutation $P$. It preserves the parity of $f_y+y$ and exchanges the
roles of the previous and next bond. Consequently it reverses every
precedence constraint. Each gate is symmetric and invariant under
swapping its two bits. It follows that $P U P=U^\top$. In particular
$P$ takes a right Perron vector to a left one.

## 3. A finite certificate for every additional trace

The [producer](verification/skew.cpp) starts with all entries $2^{107}$.
It applies $U$ 22 times, processing the least available gate index at
each step. After each eight gates and at the end of each slice it
right-shifts the whole vector to keep 108 bits in the maximum. A gate
has row sum at most five, so $2^{108}5^8<2^{128}$. The resulting
witness $v$ is checked positive and maximal at the empty mask.
No convergence assumption is needed.

For the unrounded image split $v=v_0+2^{54}v_1$ into low and high
54-bit halves. Transform them separately, using no shifts, to obtain
$w_0,w_1$. Each entry is less than $2^{54}5^H$. Set
$$
 s=\max(0,\lceil 7H/3\rceil-18),\qquad
 r=2^{54-s} w_1+\lfloor 2^{-s}w_0\rfloor=\lfloor 2^{-s}Uv\rfloor.
$$
Here $s\le34$ and $r<2^{126}$ entrywise since $5^3<2^7$. The first
seven record fields are $j,k,s,a,b,c',d$ where
$$
 a/b=\min_i r_i/v_i,\qquad c'/d=\max_i(r_i+1)/v_i.
$$
The remaining fields encode $(Pv)^\top v,(Pv)^\top w_0,(Pv)^\top w_1$
using the same eight unreduced base-$2^{32}$ digits per product sum
as in [the paired certificate](paired.md). A single accumulated
digit is below $2^{32+H}$. The producer uses exact 256-bit cross
products for the ratio comparisons.

The component ratios of the exact image lie in
$[L,V]=[2^sa/b,2^sc'/d]$. The [paired estimate (1)](paired.md)
applies with $U$ and reflection $P$ since the common empty-column mass
is at least $2^{-H}$. Thus for $K=2^{H+1}(V-L)/L<1$ the error in
$(Pv)^\top Uv/(Pv)^\top v$ as an estimate of $\rho(U)$ is at most
$(V-L)K/(1-K)$.

The same [path-tree locality estimate](paired.md) applies with
$E=4/(N2^N)$. A displacement introducing any extra horizontal
identification has the form $(aN+2km,Hm)$ with $a\ne0$. Its path
length is at least
$$
 |aN+2km|+H|m|\ge |a|N+(H-2k)|m|\ge N.
$$
Thus rooted path trees agree through depth $N-1$ with those for
any larger even horizontal period at the same vertical displacement.
Consequently $|\log T_{j,k}(N)-Np_{j,k}|\le 2jNE$.
If $[l,u]$ encloses $\rho(U)$, setting $\delta=4jNE$ gives
$$
 (1-\delta)(l/e^{4jc})^{N/2}\le s_{j,k}\le
 (1+\delta)(u/e^{4jc})^{N/2}.
$$
The exponential and outward rounding use the routines of the paired
calculation. All endpoint checks use exact rational arithmetic.

## 4. Signed tests on the joint spectrum

The [replay](skew.py) first reruns the original endpoint deductions
on the straight moments $s_{j,0}$. In particular $x_1>1$ and
$0\le x_i<b=0.0185$ for $i>1$. For real trial coefficients use
$$
 Q(x,\theta)=\sum_{a=0}^6 q_{a,0}x^a+
 \sum_{a=1}^3\sum_{k=1}^a q_{a,k}x^a\cos(k\theta).
$$
Take separate coefficient lists for the lower and upper tests
$$
 F=x(x-b)Q_{\rm low}^2,\qquad G=x^2Q_{\rm high}^2 .
$$
At every complementary eigenvalue $F\le0$ and $G\ge0$. At angle zero
both are strictly increasing for $x\ge1$ by the checked positive
coefficients of $Q(1+t,0)$. Products of cosines give half the sum of
the cosines at the sum and the difference frequencies. The nonzero
frequencies needed after expansion are precisely
$$
 1\le k\le3,\ k<j\le11,\qquad
 4\le k\le6,\ k<j\le8.
$$
There are 36 such pairs. Collect like moments before taking upper or
lower endpoints. With $h_-,h_+$ as displayed, the two strict checks are
$$
 F(e^{2N(h_-+E-c)},0)<\sum_i F(x_i,\theta_i)\le F(x_1,0),
$$
$$
 G(x_1,0)\le\sum_i G(x_i,\theta_i)<G(e^{2N(h_+-E-c)},0).
$$
Both trial arguments exceed one. The [straight-width comparison](paired.md)
$|h-c-\log(x_1)/(2N)|\le E$ now yields the claimed bounds.

The coefficient search used the same small quadratic-form solve as in
the paired calculation, with thirteen basis terms and leading coefficient
scaled to $10^{35}$. The search is outside the proof. The tests compare
direct graph deletion with both transfers on small tori, reconstruct
the witness products through height ten, and check that moving either
endpoint inward by $10^{-41}$ fails its specific inequality.

## 5. A second endpoint calculation

Run `node problems/honeycomb/verification/check_skew.cjs` from the
root. This reuses the [integer replay of the straight traces](verification/check_paired.cjs),
then computes two-column root intervals directly with a common
denominator. Instead of expanding products of cosines, it expands
$2Q$ as a Laurent polynomial in $z=\exp(i\theta)$, where each cosine
term contributes $z^k+z^{-k}$. The two signed tests are scaled by
four. The opposite exponents share a real moment by conjugacy.
The checker verifies both strict endpoint inequalities and failure of
each test one unit farther inward. It shares the coefficient data,
integer witnesses and mathematical reduction. It does not independently
derive the transfer bound.
