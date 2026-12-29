# A harmonic control uniform over all times

**Candidate proof · 29 December 2026.** Replace both pins and bonds by $x^2/2$. Fixed endpoints, both Langevin baths and the two preparations are retained, now using the matching harmonic energy $e(T)=T$. This control isolates the macroscopic effect of the initial split between kinetic and potential energy. See also the [fluctuation bound](harmonic-fluctuations.md) and the [exact stationary control](harmonic-current.md). No claim for all times in the quartic chain follows.

## Statement

For $N\ge2$ let $q_0=q_{N+1}=0$, let $e_i$ count the kinetic energy, pin and half each interior bond at $i$, and give the sole mobile endpoint a fraction $\eta\in[1/2,1]$ of each fixed-end bond. The Hamiltonian always counts every bond in full. Let
$$
A_\phi=N^{-1}\sum_{i=1}^N \phi_i e_i,\qquad
V(a)=\sum_{i=1}^{N-1}|a_{i+1}-a_i|,\qquad
M(a)=(1+\sqrt5)V(a)+(1-\eta)(|a_1|+|a_N|).
$$
The temperature profile $T_i$ and both bath temperatures belong to $[1,2]$. Damping rates lie in $[1/2,2]$. Write $\beta_i=1/T_i$. The kinetic preparation K has $q=0$ and independent Gaussian momenta of variance $2T_i$. Preparation G has density proportional to $\exp(-\sum_i\beta_i e_i)$.

Then
$$
\begin{aligned}
2N \sup_{s\ge0}|\mathbb E_K A_\phi(s)-\mathbb E_G A_\phi(s)|
\le{}&4M(\phi)+2V(\phi)\\
&+\big[16+8M(\beta)+V(T)\big]\|\phi\|_\infty .
\end{aligned}
\tag{1}
$$

For uniformly bounded tests and uniformly bounded variation of $T$ and $\phi$, this is an $O(N^{-1})$ difference in expectations at every time. At any deterministic times $s_N$ the two empirical tests themselves differ by $O_P(N^{-1/2})$ under any coupling. In fact on a whole interval $[0,L_N]$ their maximum difference is
$$
O_P\left(\sqrt{\frac{\log(N(2+L_N))}{N}}\right)
\qquad \text{if }\log(2+L_N)=o(N).
\tag{2}
$$

Thus the two preparations agree to leading order for these energy tests even over a continuous diffusive time window. This does not identify their common macroscopic profile or assert that their fluctuations agree at scale $N^{-1/2}$.

## 1. Harmonic energy coordinates

Use column vectors and write $D_a=\operatorname{diag}(a_i)$, $D=D_T$. With $b_i$ the $i$th Euclidean basis vector let $d_i=b_{i+1}-b_i$ for $1\le i<N$, $d_0=b_1$ and $d_N=-b_N$. Put
$$
K=I+\sum_{i=0}^N d_i d_i^\top,\qquad \Omega=K^{1/2}.
$$
Here $K$ denotes the stiffness matrix when used as a matrix. It has $1\le K\le5I$ in the sense of quadratic forms, by $(q_{i+1}-q_i)^2\le2(q_i^2+q_{i+1}^2)$. The full energy in coordinates $Z=(\Omega q,p)$ is $\|Z\|^2/2$, giving $e(T)=T$ by Gaussian equipartition in the canonical ensemble.

The position part of the weighted energy has stiffness
$$
K_a=D_a+\sum_{i=1}^{N-1}\frac{a_i+a_{i+1}}{2}d_i d_i^\top
+\eta(a_1 d_0d_0^\top+a_N d_Nd_N^\top).
$$
Use $\|\cdot\|$ for the operator norm and $\|\cdot\|_1$ for the trace norm. Then
$$
\|K_a-D_a K\|_1\le V(a)+(1-\eta)(|a_1|+|a_N|).
$$
Indeed each interior difference is a rank-one matrix $[(\bar a_i I-D_a)d_i]d_i^\top$ of trace norm $|a_{i+1}-a_i|$. Endpoint terms are explicit. Taking the antisymmetric part, the endpoint differences cancel and $\|[K,D_a]\|_1\le2V(a)$.

For $X=[\Omega,D_a]$ the equation $\Omega X+X\Omega=[K,D_a]$ gives
$$
X=\int_0^\infty e^{-s\Omega}[K,D_a]e^{-s\Omega}\,ds,\qquad
\|X\|_1\le V(a).
$$
This follows by differentiating $e^{-s\Omega}Xe^{-s\Omega}$ and using $\Omega\ge I$. The identity $\Omega D_a\Omega-D_aK=[\Omega,D_a]\Omega$ now yields
$$
B_a:=\Omega^{-1}K_a\Omega^{-1}=D_a+R_a,\qquad
\|R_a\|_1\le M(a).
\tag{3}
$$
Consequently $2N A_\phi=Z^\top\widehat W_\phi Z$ with $\widehat W_\phi=\operatorname{diag}(B_\phi,D_\phi)$ and $\|\widehat W_\phi\|\le\|\phi\|_\infty$ by positivity of the local energies and their sum bounded by full energy.

## 2. Dynamics and the initial contrast

Write $\Gamma=\gamma_1 b_1 b_1^\top+\gamma_N b_N b_N^\top$. Then
$$
dZ=A Z\,ds+G\,dW,\qquad
A=\begin{pmatrix}0&\Omega\\-\Omega&-\Gamma\end{pmatrix},
\qquad
GG^\top=\operatorname{diag}(0,2\Gamma D_{\rm bath}).
$$
Only the two endpoint entries of the diagonal $D_{\rm bath}$ matter. The semigroup $S_s=e^{sA}$ is contractive since $A+A^\top=\operatorname{diag}(0,-2\Gamma)$. The bath covariance is the same for both preparations, so the difference of covariances at time $s$ equals $C_s=S_s C_0 S_s^\top$, with
$$
C_0=\operatorname{diag}(-B_\beta^{-1},D).
$$
Indeed the Gibbs covariance is $\operatorname{diag}(B_\beta^{-1},D)$ and the kinetic covariance is $\operatorname{diag}(0,2D)$. Since $K_\beta\ge K/4$, we have $B_\beta\ge I/4$. Thus $\|C_0\|\le4$ and
$$
\|B_\beta^{-1}-D\|_1
=\|B_\beta^{-1}(D_\beta-B_\beta)D\|_1\le8M(\beta).
$$

The key step is to represent the extensive preparation contrast by an exact time derivative plus a trace-norm remainder. Define
$$
F=-\frac12
\begin{pmatrix}
0&D\Omega^{-1}\\
\Omega^{-1}D&0
\end{pmatrix},\qquad \|F\|\le1.
$$
Direct multiplication gives
$$
AF+FA^\top=
\begin{pmatrix}
-D&D\Omega^{-1}\Gamma/2\\
\Gamma\Omega^{-1}D/2&(\Omega D\Omega^{-1}+\Omega^{-1}D\Omega)/2
\end{pmatrix}.
$$
The off-diagonal blocks together have trace norm at most $8$ because $\|\Gamma\|_1\le4$. The lower diagonal block differs from $D$ by trace norm at most $V(T)$ from the preceding commutator bound. Hence
$$
C_0=AF+FA^\top+E,\qquad
\|E\|_1\le 8M(\beta)+8+V(T).
\tag{4}
$$

## 3. The uniform estimate

Let $W_\phi=\operatorname{diag}(D_\phi,D_\phi)$ and $F_s=S_s F S_s^\top$. Since $A$ commutes with $S_s$, equation (4) implies
$$
\operatorname{Tr}(W_\phi C_s)
=\operatorname{Tr}[(A^\top W_\phi+W_\phi A)F_s]
+\operatorname{Tr}(W_\phi S_s E S_s^\top).
$$
No integration in time is required. The matrix $A^\top W_\phi+W_\phi A$ has off-diagonal blocks $[D_\phi,\Omega]$ and its transpose. Its lower diagonal block is $-2\Gamma D_\phi$. Its trace norm is at most $2V(\phi)+8\|\phi\|_\infty$. Since $\|F_s\|\le1$, the two terms together obey the last two bounds in (1). Replacing $W_\phi$ by the exact $\widehat W_\phi$ costs at most $4M(\phi)$ by (3) and $\|C_s\|\le4$. The means of $Z$ vanish, so this trace is the full difference of test expectations multiplied by $2N$.

## 4. Uniform fluctuations and continuous observation

Each preparation separately has covariance $C^{\rm law}_s\le4I$. Indeed the initial covariance is at most $4I$ and $GG^\top\le -2(A+A^\top)$. Integrating the derivative of $S_v S_v^\top$ gives a noise contribution at most $2(I-S_s S_s^\top)$. Both laws remain Gaussian, including degenerate covariances.

Write $U=\|\phi\|_\infty>0$. The centered quadratic form $2N(A_\phi-\mathbb EA_\phi)$ has distribution $\sum_{i=1}^{2N}\lambda_i(\xi_i^2-1)$ with independent standard normals and $|\lambda_i|\le4U$. Its variance after division by $2N$ is at most $16U^2/N$. For $|z|\le1/(16U)$ the log moment generating function of the unscaled sum is bounded by $2z^2\sum_i\lambda_i^2\le64NU^2z^2$, by expanding $-z\lambda_i-\frac12\log(1-2z\lambda_i)$. Choosing $|z|=\epsilon/(64U^2)$ gives
$$
\Pr(|A_\phi-\mathbb E A_\phi|\ge\epsilon)
\le2\exp[-N\epsilon^2/(64U^2)],\qquad 0<\epsilon\le4U.
\tag{5}
$$
This includes the full energy test by taking test weights one and the full bond convention in the observable. The covariance bound is valid regardless of the preparation convention.

For (2) use a mesh of spacing $1/N$. Its size is at most $2+NL_N$. The union bound with (5) proves (2) on the mesh by (1). The same bound with the full energy test and $\epsilon=4$ shows $\|Z\|\le4\sqrt N$ at all mesh points with probability tending to one, since $\mathbb E\|Z\|^2\le8N$. On every mesh interval the two Brownian increments from its left endpoint have supremum in absolute value at most one, except with probability at most $8e^{-N/2}$ by reflection and Gaussian tails. Union over the mesh and the two laws is harmless. The integral equation then gives
$$
\sup_{v\le1/N}\|Z(s+v)-Z(s)\|
\le\left(\|A\|\|Z(s)\|/N+\sqrt2\|G\|\right)e^{\|A\|/N}=O(1)
$$
simultaneously at all mesh starts $s$, because $\|A\|\le\sqrt5+2$ and $\|G\|\le\sqrt8$ for a two-column noise matrix. The empirical quadratic tests vary by at most $O(U/\sqrt N)$ within each interval. This proves (2), without requiring the two preparations to share a noise realization.

The comparison is specific to the linear dynamics and positive pinning. The proof uses both a uniformly bounded $\Omega^{-1}$ and a deterministic linear propagator. In particular (1) alone cannot transfer harmonic conclusions to a nonlinear chain or its limiting constitutive law.
