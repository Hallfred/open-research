# Signed single-row moments for honeycomb entropy

**Candidate bound, 29 December 2026.** For unit activities and free
boundaries, in natural logarithms per vertex, the proposed interval is

    0.581700366379569565962363075913424612274258452542 <= h
                                                    <= 0.581700366379569565962363075913424612274258488527

Its width is $35985/10^{48}$, about 3.37 million times smaller than
the [skew interval](skew.md). Both endpoints round to
$0.5817003663795695659623630759134246122742585$ at 43 decimal places.
The calculation supplies no closed form. See the [source notes](literature.md)
for other proposals reporting higher precision.

Odd heights become useful because the single-row matrix is normal.
Its complex phase records both the two-column translation and a sign
lost when taking two rows at a time. A lattice rotation also gives
moments with large offsets using smaller offsets. Together these
changes allow 208 moments in two tests with 41 terms apiece. Only
77 new cylinder calculations are needed. None exceeds height 22.

From the repository root run `python3 problems/honeycomb/angular.py`
to check the endpoint deductions from the stored records. Run
`bash verify-angular.sh` to regenerate [the new data](angular-ratios.txt)
and run the [tests](verification/test_angular.py). For a separate
endpoint replay run `node problems/honeycomb/verification/check_angular.cjs`.
It uses the same records, an ordinary polynomial in $2\cos\phi$, a
$10^{-67}$ grid and a direct exponential series of degree 140. Use
`bash verify-skew.sh` and `bash verify-paired.sh` to regenerate
the two older record files. The additional calculation uses Bash,
GCC with C++20 and unsigned 128-bit integers, and Python 3.10 or newer.

## 1. Why odd heights work

Use the [brick wall](proof.md) with horizontal neighbors and the upward
edge from each $(x,y)$ with $x+y$ even. Let $T_{H,D}(N)$ count matchings
with periods $(D,H)$ and $(N,0)$, where $H\ge2$, $D\ge0$ has the
same parity as $H$, and $N\ge4$ is even. The seam from the final row
to row zero shifts columns by $-D$.

Let $A[I,J]$ count matchings of the horizontal cycle after removing
odd columns $2i+1$ for $i\in I$ and even columns $2j$ for $j\in J$.
Let $R$ translate mask indices forward by one modulo $N/2$, with
$R e_I=e_{RI}$. Translating the cycle by one column gives
$A[I,J]=A[J,RI]$, or $A^\top=AR$. Transposing once more gives
$A=R^\top AR$, so $A$ commutes with $R$ and is normal. The
[two-row Gram matrix](filtered/README.md) is $B=AA^\top=A^2 R$.

Choose a simultaneous orthonormal eigenbasis over the complex numbers.
Put $c=5817/10000$. On each common eigenvector write the eigenvalues
of $e^{-Nc} A$ and $R$ as $t_i e^{-\mathrm i\phi_i}$ and
$e^{2\mathrm i\phi_i}$ with $t_i\ge0$. This is possible because
$A^\top=AR$ and $A$ is real. At a zero of $A$ choose any compatible
angle. The scaled eigenvalues of $B$ are $t_i^2$, sorted in decreasing
order. Its positive Perron vector is fixed by $R$ and a positive
eigenvector of $A$, giving $\phi_1=0$.

For even height $H=2j$ and $D=2k$ the trace is
$\operatorname{tr}(B^j R^k)$. For $H=2j+1$ and $D=2k+1$, the
remaining row contributes $A$. An outgoing site $2l$ meets the
incoming site $2(l-k-1)+1$ in row zero. Thus the trace is
$\operatorname{tr}(B^j A R^{k+1})$. Taking real parts gives a common
formula
$$
 s_{H,D}=e^{-NHc}T_{H,D}(N)=\sum_i t_i^H\cos(D\phi_i). \tag{1}
$$
This includes the [two-row ladder](paired.md) at $H=2,D=0$.

## 2. Slices through the diagonal

For $0<D<H$ use the [skew transfer](skew.md) with
$f_y=\min(y,D)$ for $0\le y<H$, extended by $f_{y+H}=f_y+D$.
A two-column slice takes the sites $x=f_y+1,f_y+2$ in row $y$.
The proof requires only that $H+D$ be even. In particular the
precedence between gates $C_{y-1}$ and $C_y$ is periodic in $y$.
Both directions occur, since $y=0$ and $y=D+1$ have opposite
values of $f_y+y$ modulo two. Reflection about $y\mapsto D-y$
modulo $H$ still reverses the precedence constraints.

At $D=H$ use $f_y=y$. The slice is an alternating cycle of $2H$
sites. In row order, the right site of each row is joined vertically
to the left site of the next, including the closing bond from the last
to the first. Fix whether this last bond is occupied. Process the
left endpoint in row zero, the usual pair gates $C_0,\ldots,C_{H-2}$,
then the right endpoint of the last row. Each endpoint uses
$(a,b)\mapsto(a+b,a)$ if the closing bond is absent, or
$(a,b)\mapsto(a,0)$ if present. In the latter case both horizontal
edges are forbidden. Add the two images. Reversing the row order and
swapping left and right preserves this cycle.

For all these slices let $U$ denote the two-column transfer and $P$
the indicated row reflection, with $y\mapsto H-1-y$ in the diagonal
case. We have $PUP=U^\top$, every entry is positive by leaving all
internal edges empty, and $T_{H,D}(N)=\operatorname{tr}(U^{N/2})$.
Write $p_{H,D}=\lim_{N\to\infty}\log T_{H,D}(N)/N$. Here this is
$\log\rho(U)/2$.

## 3. A stronger contraction using the same witness

Use a positive vector $v$ and component bounds
$L\le(Uv)_i/v_i\le V$. We sharpen [the paired error](paired.md)
for all these matrices through $H=22$, including the older skew
records. The change is analytical. The producer does not have to
form the twelfth power.

The matrix $M=U^{12}$ counts an open strip of 24 columns in the
coordinate $x-f_y$, with prescribed incoming and outgoing masks.
An edge changes this coordinate by at most one since every increment
of $f$ is zero or one. The opposite boundaries are separated by at
least 23 steps. Imposing an outgoing mask $i$ removes its sites
one at a time. Thus $M_{ij}/M_{0j}$ is a product of at most $H$
vacancy ratios at the outgoing boundary. For two choices of incoming
mask the balls of radius 22 at each such deletion agree, including
all previous deletions.

For clarity, a vacancy probability is
$r=1/(1+\sum r_l)$ with the children taken after deleting its
root. The range is $[1/4,1]$, and the sum of the absolute log-input
derivatives of $\log r$ is at most $3/4$. Agreement through radius
22 therefore gives log error at most $(\log 4)(3/4)^{22}$ by
recursion. It follows that for each $i$ the range over $j$ of
$\log(M_{ij}/M_{0j})$ is at most
$H(\log 4)(3/4)^{22}<\log 2$.

Define $K_{ij}=M_{ij}v_j/(Mv)_i$. Normalization divides the ratio
$M_{ij}/M_{0j}$ by its average in row zero of $K$. Thus
$K_{ij}\ge K_{0j}/2$ for every $i,j$ and $K$ contracts the range
of a real vector by a factor at most $1/2$.

Let $x$ be the right Perron vector scaled so $y_i=x_i/v_i$ has
minimum one. By positivity the component bounds for $M$ are
$L^{12},V^{12}$. Hence
$$
 |y_i-(Ky)_i|\le ((V/L)^{12}-1)\max y,\qquad
 \max y-1\le q\max y,\quad q=4((V/L)^{12}-1).
$$
Using the one-step mean with left trial vector $Pv$ as in the paired
proof now gives
$$
 \left|\rho(U)-\frac{(Pv)^\top Uv}{(Pv)^\top v}\right|
 \le (V-L)\frac{q}{1-q}. \tag{2}
$$
The replay checks $q<1$. The one-step factor $V-L$ is retained since
$Px$ is the exact left Perron vector of $U$ itself.

## 4. Rotating a large displacement

For $D>H$ put
$$
 G=(D+H)/2,\qquad K=(D-3H)/2 .
$$
Then $|K|<G$. A graph automorphism sending $(D,H)$ to the translation
$(K,G)$ is given, for $\epsilon=(x+y)\bmod2$, by
$$
 (x,y)\longmapsto
 \left(1+\frac{x-3y+\epsilon}{2},\frac{x+y-\epsilon}{2}\right).
$$
On each parity class its linear part has determinant one and preserves
the lattice of parity-preserving translations. It exchanges the two
classes. The right, left and upward edges from an even site become
right, downward and left edges from an odd site. This verifies the
automorphism directly.

The other period $(2Gm,0)$ becomes $(Gm,Gm)$, equivalent modulo
$(K,G)$ to $(2Hm,0)$. Reflection in the horizontal coordinate removes
the sign of $K$. Consequently
$$
 T_{H,D}(2Gm)=T_{G,|K|}(2Hm),\qquad
 p_{H,D}=(H/G)p_{G,|K|}. \tag{3}
$$
Only the indicated multiples give the finite identity. The following
estimate justifies passing to pressure and then returning to the
desired width $N=156$.

Put $l=N$ for $D\le H$ and $l=2\lceil HN/(H+D)\rceil$ otherwise.
Any extra horizontal identification has displacement
$(aN+bD,bH)$ with $a\ne0$. A path between its endpoints has length
at least $|aN+bD|+H|b|$ and at least $2H|b|$, since vertical steps
cannot be consecutive on a simple path and the displacement has even
parity. For $D\le H$ the first bound gives $N$. For $D>H$,
$N\le |aN+bD|+H|b|+(D-H)|b|$ gives at least $2HN/(D+H)$ steps,
and the length is even. Hence rooted simple-path trees agree through
depth $l-1$ with any larger even horizontal width.

The [path-tree log series](necklaces.md) bounds the per-vertex error
by $E_l=4/(l2^l)$. This gives existence of the limit for fixed $H,D$
by the Cauchy criterion, as used in (3), and
$$
 |\log T_{H,D}(N)-N p_{H,D}|\le HN E_l .
$$
For measured periods the replay encloses $\exp(N(p_{G,|K|}-Gc))$.
Raise this enclosure to the power $H/G$ if a rotation was used.
Positive rational powers are rounded outward on the $10^{-56}$ grid
by integer root comparisons. With $\delta=2HN E_l<1$, factors
$1-\delta,1+\delta$ then enclose the effect of finite width on (1).

## 5. The two signed tests

Write $E=4/(N2^N)$, $b=0.01852$. At the new width the
[paired support test](paired.md) is checked again on the fourteen
straight moments, with its polynomial unchanged and a new rational
trial point near $e^{2N(h-c)}$. Thus $t_1^2>1$ and $t_i^2<b$
for $i>1$. Also $|h-c-(\log t_1)/N|\le E$.

Form a real polynomial in $t$ and cosines, with basis
$t^a\cos(d\phi)$. Include $(a,0)$ at even degrees zero through 12.
For $a=0,\ldots,6$ include all positive $d$ of the same parity as
$a$ up to the respective limits $6,7,8,9,10,11,14$.
For the two fixed coefficient lists in [the checker](angular.py)
put
$$
 F=t^2(t^2-b)Q_{\rm low}^2,\qquad J=t^4 Q_{\rm high}^2.
$$
Products of cosines give half the sum at the sum and difference
frequencies. Expand both tests in (1) and collect like terms before
taking interval endpoints. The complementary spectrum contributes
nonpositively to $F$ and nonnegatively to $J$. At $\phi=0$ both
tests increase strictly on $[1,\infty)$ by the positive shifted
coefficient checks. With the displayed candidates $h_-,h_+$,
the two strict checks are
$$
 F(e^{N(h_-+E-c)},0)<\sum_i F(t_i,\phi_i)\le F(t_1,0),
$$
$$
 J(t_1,0)\le\sum_i J(t_i,\phi_i)<J(e^{N(h_+-E-c)},0).
$$
Both trial arguments exceed one. This proves the stated refinement
subject to the derivations above.

## 6. Reproduction details

The [new producer](verification/angular.cpp) uses the
[skew record format](skew.md) with the first two fields now **full**
height and displacement. For $D<H$ the same 108-bit normalization
and split product calculation run for 34 iterations. For $D=H$ keep
$\min(108,125-\lceil 7H/3\rceil)$ bits and normalize only after
each whole slice. The two endpoint choices have combined maximum
growth $(2^2+1^2)5^{H-1}=5^H$, so the whole image fits safely.
For both cases split into 54-bit halves for the exact final transform
and use the same shift $\max(0,\lceil 7H/3\rceil-18)$ and unreduced
base-$2^{32}$ product digits. For an eight-gate batch, the growth
bound $5^8<2^{19}$ leaves the 108-bit vector below $2^{127}$. Each
unrounded 54-bit half grows by at most $5^{22}<2^{52}$. After
shifting the combined image as above, fewer than $2^{126}$ units
remain, and the sum of at most $2^{22}$ digits per position stays
below $2^{54}$. The three largest simultaneous vectors
at height 22 take 192 MiB. The extra vector in the diagonal computation
is needed only through height 16.

The trial search solved small quadratic forms using approximate moment
midpoints as in the paired calculation, updating the leading trial
point and scaling the degree-12 coefficient to $10^{40}$. Its numerical
accuracy is unnecessary for verification. The tests check graph counts
against both row and slice transfers, verify all rotations as finite
graph isomorphisms, reconstruct small witnesses, and check the cosine
expansion and the effect of moving either endpoint inward by $10^{-48}$.
