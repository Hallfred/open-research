# Smooth energy tests and persistence of the initial randomness

**Candidate results · 29 December 2026.** Work on $I=(1/4,3/4)$ with the
[quartic chain](README.md), either preparation and the prescribed baths.
Let $T$ be a fixed Lipschitz initial profile. Write $x_i=i/(N+1)$,
$\mu_i=e(T(x_i))$, and
$$
 X_N(\phi)=\frac1{\sqrt N}\sum_i\phi(x_i)(E_i(0)-\mu_i),\qquad
 Y_N(\phi,s)=\frac1{\sqrt N}\sum_i\phi(x_i)(E_i(s)-\mu_i).
$$
Times here are microscopic. Throughout, $t=t_N=o(N^{3/4})$.

* For G, each fixed smooth interior test retains its initial fluctuation
  throughout $[0,t]$.
* For K, a test with a broad plateau retains an independent Gaussian
  contribution from that plateau at any prescribed time. This gives
  a gap between the two scalar laws without assuming convergence under K. This alone need not imply a vanishing decision error.
* Whenever a joint limit under K exists with a locally integrable spatial
  primitive, the observed field is the initial Gaussian field plus an
  independent random distribution. Tightness in $H^{-1}(I)$ suffices.
* Tapering the [snapshot contrasts](snapshot.md) gives simultaneous
  classification for every fixed unknown $C^r$ profile throughout
  $t=o(N^{3r/(4r+2)})$.

## 1. A bound for smooth tests under G

Take
$$
 W=\lceil (\log N)^2+t^{4/3}\rceil,\qquad
 D=A(\log N+t^2/N).
$$
Then $D^{3/2}=o(W)$ and $t\sqrt D=O(W)$. Indeed $t^3/N^{3/2}\le t$,
$t^2/\sqrt N\le t^{4/3}$ and $t\sqrt{\log N}\le C(t^{4/3}+\log^2 N)$
for $t\le N^{3/4}$. Consider at most $N$ deterministic tests
$C_b(s)=\sum_i b_i E_i(s)$ supported in the middle half. Suppose for
scales $W=o(H)$ and $H\le M\le N$ that at most $C H$ differences
$\Delta b_i=b_{i+1}-b_i$ are nonzero per test and
$|\Delta b_i|\le C/(H\sqrt M)$. With probability $1-O(N^{-40})$,
$$
 \max_b\sup_{s\le t}|C_b(s)-C_b(0)|
 \le C' t\sqrt{D/(HM)}. \tag{1}
$$

Use the deterministic Hamiltonian chain without baths on all $N$ sites.
The [stopped density argument](gibbs-patches.md) in §§2–3
applies with the full interval and $m=N$. There are no frozen exterior
neighbors. In particular the log density drift is bounded by
$C\sqrt{ND}/N$ on the stopped mesh, so its time integral is at most
$D/2$ on the doubled bounds for sufficiently large fixed $A$.
The sixth-power estimate applies since $D^{3/2}=o(N)$.

For each test also control its instantaneous derivative
$J_b=\sum_i\Delta b_i j_i$, using the rightward current $j_i$ of the
[continuity equation](local.md). At time zero, conditionally on the
positions, this is centered Gaussian with variance at most
$$
 \frac{C}{H^2 M}\sum_{i\in U_b}(1+|q_i|^6),
$$
where $U_b$ contains the endpoints of all active bonds. The same
order-statistic argument from section 2 of the density proof bounds the
sum by $C(H+D^{3/2})=O(H)$ except with probability $O(e^{-10D})$.
It applies to arbitrary deterministic subsets. Thus the threshold
$C'\sqrt{D/(HM)}$ fails with probability $O(e^{-10D})$ at time zero.
The stopped change of variables costs at most $e^D$ at each mesh time.
A union bound over tests and mesh times is absorbed by the choice of
$A$. Between mesh times $|\dot J_b|\le C D^{3/2}/\sqrt M$ on the
coordinate bounds, so spacing $N^{-4}$ suffices. Section 6 of the same
proof compares the nominal and actual currents on the middle half to
exponential accuracy, since $D=O(1+\log N+t^{4/3})$. Integrate the
resulting bound to get (1).

Take $M=H=N$ and $b_i=\phi(x_i)/\sqrt N$ for fixed
$\phi\in C_c^\infty(I)$. Then (1) gives
$\sup_{s\le t}|Y_N(\phi,s)-X_N(\phi)|=o_P(1)$ under G. In particular
the [initial joint Gaussian limit](static.md) persists for any fixed
finite collection of such tests, even at path-dependent observation times.

## 2. One test that separates the preparations

Fix any deterministic $s_N\in[0,t]$. Let $\phi$ be smooth, equal to one
on $P=[3/8,5/8]$, between zero and one, and zero outside $P$ and two
adjoining transition intervals of width $1/200$ each. Put
$$
 V_P=\int_P v_K(T(x))\,dx,\qquad V_G=\int_I\phi(x)^2v_G(T(x))\,dx.
$$
Then $V_P-V_G\ge3/32-(9/2)/100>0$ by the
[static bounds](static.md) $v_K-v_G\ge3/8$ and $v_G\le9/2$.

Under K use [the cut comparison](snapshot.md) in section 2 at every
bond with a nonzero weight difference. The scaled test has total
variation $O(N^{-1/2})$. Hence its change up to $s_N$ is, up to
$o_P(1)$, a function of the initial momenta in the transition intervals
enlarged by $L+2$ sites at either end, with $L=O(1+\log N+t^{4/3})=o(N)$.
The initial contribution from the remaining plateau sites is independent
of this function and of all remaining initial terms. It converges to
$\mathcal N(0,V_P)$. Therefore, writing $Y_N=Y_N(\phi,s_N)$,
$$
 \limsup_N|\mathbb E_{\rm K}e^{i\xi Y_N}|
 \le e^{-\xi^2 V_P/2}< e^{-\xi^2 V_G/2}
 =\lim_N|\mathbb E_{\rm G}e^{i\xi Y_N}|\qquad(\xi\ne0).
$$
Every weak subsequential limit under K is a convolution with
$\mathcal N(0,V_P)$, since tightness of the sum implies tightness
of the remaining term. The characteristic function comparison itself
requires no tightness under K. It also works on uncentered observations
because deterministic translations leave the absolute value unchanged.

## 3. An independent remainder for field limits under K

Let $Y_N(\cdot)=Y_N(\cdot,s_N)$, still at a deterministic time. Suppose
along a subsequence that $(X_N,Y_N)$ converges jointly on finite families
of smooth interior tests to random distributions $(X,Y)$, and $Y$ almost
surely has a locally integrable spatial primitive on $I$. The same is
true of $X$ by the [initial partial-sum limit](static.md). Then
$$
 Y=X+R,\qquad R\text{ independent of }X. \tag{2}
$$
Here $X$ is Gaussian with covariance $\int_I \phi\psi\,v_K(T)$.

To see this, fix smooth compactly supported test functions $f,g$ in $I$.
For $0<\eta<1/2$ and mesh width $a$ approximate $g$ by a smooth staircase
$g_{a,\eta}$. Take the value $g(ka)$ at successive grid points, and on
each cell join the two values by a fixed smooth step rescaled to the
central subinterval of length $\eta a$, constant elsewhere. For small
$a$ all supports lie in a common compact subinterval. The uniform error
is $O_g(a)$ and the derivative is bounded by $C_g/\eta$. The derivative
is supported on a finite union $U$ of total length at most $C\eta$.

At fixed $a,\eta$ the cut comparison shows that
$(Y_N-X_N)(g_{a,\eta})$ under K is a function of the initial momenta
on $U$ enlarged by $L+2$ sites at each end, up to $o_P(1)$. Omitting
these sites from $X_N(f)$ costs at most $C_f\sqrt\eta+o(1)$ in $L^2$ by
independence and the bounded site variances. The remaining sum is
independent of the approximating function of those momenta. Passing to
the joint limit thus gives, with $R=Y-X$,
$$
 \left|\mathbb E e^{iX(f)+iR(g_{a,\eta})}
 -\mathbb E e^{iX(f)}\,\mathbb E e^{iR(g_{a,\eta})}\right|
 \le C_f'\sqrt\eta .
$$
At fixed $\eta$, as $a\to0$ the derivatives converge weakly against
every $L^1$ function on that compact subinterval. Indeed integration by
parts gives convergence against smooth functions, then the uniform
derivative bound gives the claim by density. Pairing with the spatial
primitive of $R$ yields $R(g_{a,\eta})\to R(g)$ almost surely.
Use bounded convergence and then let $\eta\to0$. Arbitrary real linear
combinations in $f,g$ give the joint characteristic function factorization
for all finite families, proving (2).

In particular, tightness of $Y_N$ in $H^{-1}(I)$ suffices for joint
subsequences with this property. Initial partial sums are tight in the
uniform topology after interpolation, and their step versions differ
by $o_P(1)$ uniformly by the initial fourth-moment bound and a union
bound. Using the grid $i/(N+1)$ instead of $i/N$ only changes the interpolation by a vanishing deterministic time shift. The step functions on that grid have jumps at exactly $x_i$. Their distributional derivatives $X_N$ are consequently tight
in $H^{-1}(I)$. Every element of $H^{-1}(I)$ is the derivative of an
$L^2$ function, for instance by solving the Dirichlet Poisson equation.
No such tightness for the observed field is established here.

## 4. A tapered snapshot contrast for unknown profiles

Keep the [snapshot statistic](snapshot.md), including its group means
$P_b$, and modify only the contrast $D_b$. In each block of length $M$
replace the energy sum in that contrast by the weighted sum with
$$
 H=1+\lfloor M/100\rfloor,\qquad
 a_k=\min\{1,k/H,(M+1-k)/H\},\qquad 1\le k\le M.
$$
The same taper at each offset in every block preserves order-$r$ finite
difference cancellation. Choose
$$
 W=o(M),\qquad M=o(N^{2r/(2r+1)}).
$$
This is possible for $t=o(N^{3r/(4r+2)})$. The group count
$B\gg\log N$ and $M\gg\log N$.

For G, the [static moment estimate](static.md) applies to these
contrasts since the normalized taper has total variation $O_r(M^{-1/2})$.
Their initial deterministic means from $e(T_i)$ are $o(1)$ by the same
finite difference bound. Their initial second moments are at most
$v_G(T_b^0)+o(1)$ since $M^{-1}\sum a_k^2\le1$. The two-group
fourth-moment argument still applies, so the upper bound holds for
their empirical mean square up to $o_P(1)$. Each contrast has
$O_r(H)$ active gradients of size at most $C_r/(H\sqrt M)$, including
the jumps across block boundaries. Equation (1) controls all contrasts
throughout the window with error $O_r(W/M)=o(1)$.

For K, condition on the initial momenta in the union of the comparison
intervals for all active gradients. This costs at most $2H+O(L+1)$
sites per block. At least $(0.98-o(1))M$ plateau sites remain per block.
The independent centered interior contrasts therefore have variance at
least $1.96\mu_b^2-o(1)$ with bounded fourth moments. The sum of absolute
gradients is $O_r(M^{-1/2})$, so the comparison and time mesh bounds
from the snapshot proof still apply. Its conditional projection argument
gives the required simultaneous lower bound on mean square. Together
with the unchanged control of $P_b$, this yields
$$
 \inf_{s\le t} S_{\rm G}(s)\ge3/16-o_P(1),\qquad
 \sup_{s\le t} S_{\rm K}(s)\le-33/200+o_P(1).
$$
The kinetic margin uses $(1.96-5/3)(3/4)^2=33/200$.

To apply this version, pass `tapered=True` to [the snapshot code](experiments/snapshot.py). The default remains the original rule. For $M<100$ the weights are all one, so this taper does not address the small-block bias found in [the numerical trial](trial.md).

## 5. If the initial profile is known

Subtract $\mu_i$ within the tapered contrast only. Leave the empirical group means untouched. The order-$r$ trend remainder is now exactly zero. Use $r=1$, the same taper, and $W=o(M)$, $M=o(N)$. For any fixed Lipschitz profile, this proves consistency at any one prescribed time $o(N^{3/4})$. Indeed §1 still gives uniform control under G. For K use the one-time projection bound of [the snapshot proof](snapshot.md#3-a-lower-bound-that-survives-arbitrary-shifts) with $B\to\infty$. The additional restriction $M=o(N/\log N)$ restores the simultaneous statement at $t=o((N/\log N)^{3/4})$. This version requires access to the initial mean profile. The code implements the unknown-profile rule of §4.
