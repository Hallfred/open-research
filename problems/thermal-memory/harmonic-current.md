# A fixed-end control with an exact stationary current

**Quadratic pins and bonds only.** This control uses the same wall convention, unit mass, bath temperatures $a,b$ and common friction $\gamma>0$. Set $\Delta=a-b$, $\bar T=(a+b)/2$, and let $u>0$ satisfy $2\cosh u=3+\gamma^{-2}$. We obtain
$$
 J_N=\frac{\Delta}{2\gamma}
      \frac{\sinh((N-1)u)}{\sinh(Nu)}.
$$
At unit friction the conductances at $N=2,3,4,5,6$ are $1/8,2/15,15/112,28/209,209/1560$. In the limit
$$
 \lim_{N\to\infty}J_N
 =\frac{\gamma\Delta}
 {1+3\gamma^2+\sqrt{(1+3\gamma^2)^2-4\gamma^4}} .
$$
This agrees with [Roy and Dhar, equation (2.6)](https://arxiv.org/pdf/0711.4318), taking their $k,k',k_0,m,k_B$ equal to one. For $\gamma=1$ the limit is $(1-\sqrt3/2)\Delta$. The current is additive in the temperatures at every size but $NJ_N$ diverges for unequal baths. A numerical test of additivity by itself would miss this failure of Fourier scaling.

## Covariance calculation

The drift in $(q,p)$ coordinates has lower blocks $-K,-\Gamma$ with $K$ tridiagonal, diagonal three and neighbor entries minus one, and $\Gamma$ diagonal with $\gamma$ only at the ends. In [energy coordinates](harmonic.md) the semigroup is contractive. Any eigenvector with imaginary-axis eigenvalue would have zero endpoint momenta. At nonzero frequency its endpoint positions would vanish too, and the tridiagonal force equation would force all positions to vanish by induction. Zero frequency is impossible since $K$ is positive definite. Thus the drift is stable and the Lyapunov covariance equation has a unique solution.

Write $X=\mathbb E qq^\top$, $C=\mathbb E qp^\top$, $P=\mathbb E pp^\top$ and $D$ diagonal with bath temperatures at the two ends and zeros elsewhere. In stationarity,
$$
 C+C^\top=0,\qquad P=XK+C\Gamma,\qquad
 [C,K]=\Gamma P+P\Gamma-2\Gamma D .
$$
Define $f_i=\Delta\sinh((N-i)u)/(2\gamma\sinh(Nu))$ for $0\le i\le N$.
Then $f_N=0$, $f_0=\Delta/(2\gamma)$ and
$$
 f_{j-1}+f_{j+1}=(3+\gamma^{-2}) f_j,\quad 1\le j<N.
$$
Use $C_{ij}=f_{j-i}$ for $j>i$, extending by antisymmetry, and take $P_{ij}=\bar T\,1_{i=j}+h_{i+j}$ for one-based indices, with
$$
 h_2=\Delta/2-f_1/\gamma,\quad
 h_j=-f_{j-1}/\gamma\ (3\le j\le N),\quad
 h_{N+1}=0,\quad h_{2N+2-j}=-h_j .
$$

The commutator $[C,K]$ vanishes in the interior. Its first row consists of $-2f_1$, then $-f_j$ at columns $2\le j<N$, and zero at $N$. The last row is the negative reversal. This proves the third covariance equation. To obtain a symmetric $X=(P-C\Gamma)K^{-1}$ it remains to check
$$
 [K,P]=KC\Gamma+\Gamma CK .
$$
Again all interior entries vanish. On row one at $2\le j<N$ this is $h_j=\gamma(3f_{j-1}-f_{j-2}-f_j)$ with the diagonal entry of $C$ interpreted as zero, so omit $f_0$ on the right for $j=2$. The recurrence and $h_2$ give exactly these identities. The $(1,N)$ corner condition for $N\ge3$ is $2h_N=2\gamma(3f_{N-1}-f_{N-2})$, using $f_N=0$. At $N=2$ it reads $2h_2=6\gamma f_1$. Reflection and antisymmetry supply the other entries.

The left bath supplies $\gamma(a-P_{11})=f_1$, as claimed. At any fixed interior macroscopic coordinate $P_{ii}\to\bar T$ exponentially in the distance to the nearer wall. The nonzero current persists while the interior temperature approaches a constant. This example also has the [uniform mean comparison](harmonic.md) and [distinct fluctuation laws](harmonic-fluctuations.md).

The [exact covariance tests](verification/test_harmonic.py) use rational arithmetic to compare both matrices $C,P$ with an independently assembled Lyapunov system for fifteen size/friction combinations. The finite formula here is a control calculation with no priority claim.
