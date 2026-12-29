# Preparation tests with weak imposed temperature patterns

**Candidate result · 29 December 2026.** The [pinned quartic chain](README.md)
has both bath temperatures fixed at $T_*\in(1,2)$ and both frictions fixed
as the profiles vary. The tests here probe a chain by applying known
small temperature changes in the initial data. They complement passive
observation of a chain with a fixed profile. They require no assumed heat
equation.

Let $s_N=o(N)$ be any microscopic horizon. At any prescribed observation
time in $[0,s_N]$, there are smooth profiles tending to the constant
$T_*$ in every fixed $C^r$ norm for which the G and K laws of a **single
energy snapshot** have total variation tending to one. The construction
gives a randomized experiment with a specified test. This statement
concerns a sequence of profiles depending on the system size, and
does not establish such a separation for the unperturbed constant profile.

## 1. A single perturbation

Take a smooth bump $\psi$ supported in $(0,1)$ with
$0\le\psi\le1$ and $J_2=\int\psi^2>0$. Define

$$
\mu=e(T_*),\qquad
A=e'(T_*)J_2,\qquad V=v_G(T_*)J_2,\qquad
I=\frac{e'(T_*)^2}{2\mu^2}J_2.
$$

The [static variance gap](static.md) gives $A/\sqrt V>\sqrt I$.
Fix $h>0$. Compare two possible initial temperatures
$T_*+\varepsilon h\psi/\sqrt N$ with $\varepsilon=\pm1$.
For either preparation measure

$$
Y(s)=N^{-1/2}\sum_i\psi(x_i)(E_i(s)-\mu).
$$

Under G the two initial limits are normal with means
$\varepsilon hA$ and variance $V$ by the static calculation and
Taylor expansion of $e$. These limits persist throughout the horizon.
Indeed, under the reference G with profile $T_*$ the canonical density
is stationary under Hamiltonian motion and the matched endpoint
Langevin terms. The energy continuity equation gives

$$
\dot Y(s)=\sum_i(a_{i+1}-a_i)j_i(s),\quad
a_i=\psi(x_i)/\sqrt N,\quad
j_i=-\tfrac12(p_i+p_{i+1})W'(q_{i+1}-q_i).
$$

There are no boundary noise terms because the test vanishes there.
Nonadjacent currents at any one time have zero covariance by independence
of the centered Gaussian momenta and all positions. Each current has
uniformly bounded second moment. For example the marginal density of
a single $q_i$ is proportional to $e^{-W(q_i)/T_*}$ times an even
function decreasing in $|q_i|$. This follows by integrating from both
ends, since products and convolutions preserve even unimodality on
the line. For convolutions this follows by decomposing each factor
into indicators of centered intervals. Hence $|q_i|$ is stochastically
dominated by its one-pin law.

Each gradient is $O(N^{-3/2})$, so
$\mathbb E_0|\dot Y|^2=O(N^{-2})$ under the reference law. Thus

$$
\mathbb E_0 \sup_{s\le s_N}|Y(s)-Y(0)|^2\le C s_N^2/N^2.
$$

The second moment of either perturbed G likelihood ratio with respect
to the reference is uniformly bounded by the partition calculation
in §2 below. Cauchy–Schwarz transfers convergence in probability of
this supremum to the perturbed preparations.

The sign of $Y$ therefore identifies the imposed sign under G with
limiting success probability $q_G=\Phi(hA/\sqrt V)$ for a fair choice
of sign. Here $\Phi$ is the standard normal distribution function. Under K
even observing the full initial momenta gives best possible success
$q_K+o(1)$ with $q_K=\Phi(h\sqrt I)<q_G$. This follows from the
[Gaussian input likelihood calculation](information.md) with parameter
difference $2h/\sqrt N$. With equal prior probabilities the optimal
success is half of one plus total variation, by choosing the region
where one density dominates the other.

The dynamics are the same randomized map for the two signs. Thus no
rule operating only on the final energy observation can outperform this
K bound when guessing the sign. By the triangle inequality, at least
one of the two imposed signs yields a G versus K distance on the energy
snapshot of at least $q_G-q_K-o(1)$. In this two-profile comparison
the better sign may depend on $N$.

## 2. Many independent signs

Choose integer $B\to\infty$ with
$B=o(\log(N/(1+s_N)))$, and let $M=\lfloor N/(2B)\rfloor-1$.
One choice of $B$ is the integer part of the square root of that log
for sufficiently large $N$. Use $B$ blocks of $M$ sites starting at
$k_b+1$, where $k_b=\lfloor N/4\rfloor+(b-1)(M+1)$.
For $j=1,\dots,M$ put $\psi_j=\psi(j/(M+1))$. Choose independent fair
signs $\varepsilon_b$, and set

$$
T_{k_b+j}=T_*+\varepsilon_b\frac{h}{\sqrt M}\psi_j
$$

on each block, with $T_*$ elsewhere. The continuous extension is given
by the same scaled bumps on each block, zero change elsewhere.
Each derivative of fixed order $r\ge0$ of the perturbation is
$O_r(B^r/\sqrt M)=o(1)$ because $\psi$ vanishes near the ends.
In particular the profiles eventually lie within the allowed range.

Compute the $B$ statistics
$Y_b(s)=M^{-1/2}\sum_{j=1}^M\psi_j(E_{k_b+j}(s)-\mu)$.
Decode each sign as $+1$ for $Y_b>0$ and $-1$ otherwise. **Only after
decoding** compare with the recorded pattern. Classify the preparation
as G if the fraction correctly decoded exceeds $(q_G+q_K)/2$ and as K
otherwise. The decoder, observation time and dynamics must not receive
the signs as extra inputs. The evaluator uses them to check the answers.

### Under G

For any deterministic pattern the initial block statistics have the
normal limits of §1 with the prescribed signs. Every pair converges to
independent normals with those means and variance $V$. To see uniformity
over patterns, note that the inverse temperature arrays have total
variation $O(B/\sqrt M)=o(1)$ and largest jump $O(M^{-3/2})$.
Tilting any one or two block statistics by fixed real parameters
preserves these estimates. Apply the normalized transfer argument in
[static.md](static.md) to the ratio of partition functions. The
linear term is $\varepsilon_b h A+o(1)$ per block by Taylor expansion
of $e$, the second derivative gives $V+o(1)$, and the cubic remainder
is $O(M^{-1/2})$ for fixed tilt parameters. There is no quadratic
cross term for disjoint tests. All estimates apply to every sequence
of patterns and block choices, extracting a subsequence with the
relevant signs fixed if necessary. The initial fraction of correct
answers tends in probability to $q_G$ since its variance is $O(1/B)+o(1)$.
For any fixed small $\eta>0$ the fraction with $|Y_b(0)|\le\eta$
converges by the same argument to the corresponding normal mass.

Now use the stationary reference at $T_*$. The current estimate of
§1 on each block gives
$\mathbb E_0\sup_{s\le s_N}|Y_b(s)-Y_b(0)|^2\le C s_N^2/M^2$.
Write $\beta_*=1/T_*$, and let $d_i=T_i^{-1}-\beta_*$. The full path
likelihood can be calculated on the initial variables and independent
noise. Only the initial density changes, and its likelihood ratio $R$
satisfies

$$
\mathbb E_0 R^2=
\frac{Z_N(\beta_*+2d)Z_N(\beta_*)}{Z_N(\beta_*+d)^2}
\le e^{CB}.
$$

Indeed the transfer estimate applies also to $2d$. The bulk first
derivatives cancel and $\sum_i d_i^2=O(B)$. The exterior profiles
agree. A union bound and Cauchy–Schwarz show for every fixed $\eta>0$,

$$
\Pr_{\mathrm G}\!\left(\max_b\sup_{s\le s_N}
 |Y_b(s)-Y_b(0)|>\eta\right)
\le e^{CB}\sqrt B\,s_N/(M\eta)=o(1).
$$

The choice of $B$ absorbs the exponential and polynomial factors.
Only blocks initially within $\eta$ of zero can then change their sign.
Letting $\eta$ decrease to zero proves convergence of the fraction of
correct answers to $q_G$, uniformly throughout the horizon, under G.

### Under K

Consider the randomized experiment. Condition on the entire initial
momentum array and the independent bath noises. Each output sign is now
fixed. Because the prior factorizes, the initial momenta are independent
across blocks given the signs and the outside variables do not depend on
the signs, the conditional distribution of the true signs also factorizes.
Let $P_b$ be the larger posterior sign probability in block $b$.
Each predicted answer is correct with conditional probability at most
$P_b$. The conditional variance of the fraction correct is at most
$1/(4B)$. Thus this fraction is at most $B^{-1}\sum_b P_b+o_P(1)$.
The $P_b$ are independent and bounded under the joint experiment. Their
common expectation tends to $q_K$ by the same two-normal likelihood
calculation as in §1 with $N$ replaced by $M$. Therefore the K fraction
is at most $q_K+o_P(1)$, even for a decoder using all blocks together.

This last statement holds at any one prescribed observation time in the
horizon, or at one time chosen by a rule using the trajectory without
the signs. It makes no assertion about all possible observation times
simultaneously under K.

### What this yields

Both classification errors tend to zero in the experiment with a
recorded random pattern. The G error tends to zero uniformly in the
pattern. At each $N$ and for any prescribed sequence of observation
times one may therefore select a deterministic pattern with K error
at most the average and obtain the asserted total-variation separation.
The random experiment needs no search for those patterns.

This result uses small deliberately imposed temperature perturbations.
It is a test of the information accessible in the energy field. It
does not locate the relaxation time of either preparation at a single
unchanged temperature profile and does not assert failure of a common
hydrodynamic mean.
