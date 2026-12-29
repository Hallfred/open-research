# Finite chains and the one-snapshot test

**Exploratory protocol · 29 December 2026.** The [candidate theorem](snapshot.md) gives no sample-size guidance. This study probes how the rule fails on finite chains. Each decision uses one snapshot. Success counts aggregate independent simulated chains for evaluation. These times are microscopic.

## Numerical model

[The trial](experiments/trial.py) uses the Hamiltonian and full wall bonds of the [research question](README.md). Set both baths and the initial profile to $1.5$, both frictions to 1 and $N=2048$. Generate 128 samples of each preparation. For G compute the finite right messages on 80 Gauss–Legendre nodes in $[-5,5]$. With symmetric quadrature kernel $B$ and end vector $h$ as in [the exploratory quadrature](experiments/equilibrium.py), take $r_N=h$ and $r_i\propto B r_{i+1}$. Sample the first node with weights $h_j r_1(j)$, then each following node with weights $B_{kj}r_i(j)$ conditional on the preceding node $k$. The message factors telescope and give the full finite quadrature measure. Gaussian momenta are independent. K uses $q=0$ and twice the 128-node bulk energy as momentum variance.

The BAOAB splitting uses a half force kick, half drift, exact thermalization step on the two endpoint momenta, half drift and half kick. See [Leimkuhler and Matthews](https://arxiv.org/pdf/1203.5428) for the splitting. One thermalization step of size $h$ takes $p$ to $e^{-h}p+\sqrt{T(1-e^{-2h})}Z$. Use two step sizes $1/32,1/64$ on the same initial data and coupled Brownian increments. For two consecutive fine standard normals the coarse normal is $(e^{-h}Z_1+Z_2)/\sqrt{1+e^{-2h}}$ with $h=1/64$. Record the kinetic energy injected during these steps separately. The maximum over trials of the absolute residual
$$
 |\mathcal H(s)-\mathcal H(0)-Q_L(s)-Q_R(s)|/N
$$
checks accumulated splitting error in total energy. This is not a bound on state errors. Long-time paths can diverge under step refinement. Momentum samples and bath paths use separate NumPy random streams.

## First run

Run `python3 -m experiments.trial` with NumPy, seed 29122026. Use the [original score](snapshot.md) with adjacent blocks. The six lengths from 4 to 128 are all reported. The same sample contributes to multiple columns and times. A row is a set of 128 trials per preparation, even when two integrators are shown.

| Law | Step | Time | Energy/site | Max residual/site | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| G | 1/32 | 0 | 1.312225 | 0.000e+00 | 128 | 128 | 124 | 120 | 117 | 95 |
| G | 1/32 | 1 | 1.312174 | 8.395e-05 | 128 | 128 | 124 | 120 | 117 | 97 |
| G | 1/32 | 4 | 1.312149 | 1.115e-04 | 128 | 128 | 126 | 121 | 115 | 96 |
| G | 1/32 | 16 | 1.312156 | 1.402e-04 | 128 | 128 | 126 | 120 | 116 | 102 |
| G | 1/32 | 64 | 1.312600 | 1.127e-04 | 128 | 128 | 125 | 120 | 115 | 104 |
| G | 1/64 | 0 | 1.312225 | 0.000e+00 | 128 | 128 | 124 | 120 | 117 | 95 |
| G | 1/64 | 1 | 1.312174 | 2.112e-05 | 128 | 128 | 124 | 120 | 117 | 97 |
| G | 1/64 | 4 | 1.312151 | 2.771e-05 | 128 | 128 | 126 | 121 | 115 | 96 |
| G | 1/64 | 16 | 1.312165 | 3.494e-05 | 128 | 128 | 126 | 120 | 116 | 102 |
| G | 1/64 | 64 | 1.312627 | 3.149e-05 | 128 | 127 | 121 | 114 | 115 | 99 |
| K | 1/32 | 0 | 1.311832 | 0.000e+00 | 47 | 72 | 82 | 79 | 66 | 68 |
| K | 1/32 | 1 | 1.311672 | 2.254e-04 | 1 | 36 | 65 | 70 | 65 | 66 |
| K | 1/32 | 4 | 1.311997 | 3.219e-04 | 0 | 0 | 36 | 61 | 59 | 66 |
| K | 1/32 | 16 | 1.312276 | 3.235e-04 | 0 | 1 | 2 | 26 | 49 | 68 |
| K | 1/32 | 64 | 1.312737 | 2.673e-04 | 0 | 4 | 12 | 24 | 25 | 40 |
| K | 1/64 | 0 | 1.311832 | 0.000e+00 | 47 | 72 | 82 | 79 | 66 | 68 |
| K | 1/64 | 1 | 1.311793 | 5.606e-05 | 1 | 36 | 65 | 70 | 65 | 66 |
| K | 1/64 | 4 | 1.311857 | 7.979e-05 | 0 | 0 | 36 | 61 | 59 | 66 |
| K | 1/64 | 16 | 1.312133 | 8.174e-05 | 0 | 1 | 2 | 26 | 49 | 68 |
| K | 1/64 | 64 | 1.312836 | 7.749e-05 | 0 | 1 | 11 | 26 | 32 | 42 |

## Failure analysis and reserved experiment

For K at time zero with bulk mean $\mu$, the block averages $A_1,A_2$ are independent with variance $2\mu^2/M$. Thus $P=(A_1+A_2)/2$ obeys $\mathbb E P^2=(1+1/M)\mu^2$. For $D=\sqrt{M/2}(A_1-A_2)$ we have $\mathbb E D^2=2\mu^2$. The expected original score under K is therefore $\mu^2(5/M-1)/3$, which even has the wrong sign at $M=4$. The expectation is zero at $M=5$. This is a genuine small-block failure of the prescribed decision rule. At longer times local exchanges also reduce the observed difference between G and K. Increasing $M$ reduces the number of independent spatial comparisons.

Before evaluating a new seed, fix the following choices.

- Keep $T=1.5$, $N=2048$, 128 trials per law, 80 nodes, both time steps and all block lengths. Use seed **29122027** at times 0, 1 and 4. The primary comparison is the K success count at $M=4,s=0$, with the corresponding G count reported alongside. The secondary comparison is $M=32,s=4$. Report other sizes for context.
- Test the correction $5A_1 A_2/3-D^2$. Its expectation at time zero in K is $-\mu^2/3$ for every block length. This correction subtracts $5D^2/(6M)$ from each original score. For the limiting theorem the modified score still works since $\sum D_b^2/B$ is bounded in probability for G, and the correction only lowers the score for K.
- Also compare a method for **constant profiles only**. Pool all the individual block averages $A_j$ used by the original test. Choose G if $\tfrac32\bar A^2>M\operatorname{Var}_{\rm sample}(A_j)$, using divisor one less than the number of blocks. The coefficient $3/2$ is inside the gap between $4/3$ and 2. This exploratory comparison uses an additional assumption of spatial constancy. Its performance cannot be generalized to an unknown temperature trend.

Success counts are descriptive. The comparison uses paired observations across rules, and each preparation has its own error rate. Numerical tests do not certify the continuous sampler or dynamics. Neither run estimates thermal conductivity.

## Reserved run

The [protocol and code](https://github.com/Hallfred/open-research/commit/c158c2236d4c4d6395c784388a01c9bb7be9db77) were committed before running `python3 -m experiments.holdout`. The following are correct decisions out of 128 for each law with step $1/64$. With step $1/32$ all counts agreed except that K at time 4 and length 32 gave 56 original successes instead of 57.

| Time | Sites/block | G original | G cross | G pool | K original | K cross | K pool |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 128 | 128 | 128 | 47 | 113 | 128 |
| 0 | 8 | 128 | 127 | 128 | 78 | 98 | 123 |
| 0 | 16 | 126 | 123 | 123 | 83 | 91 | 115 |
| 0 | 32 | 121 | 120 | 120 | 70 | 73 | 106 |
| 0 | 64 | 114 | 113 | 116 | 73 | 74 | 92 |
| 0 | 128 | 108 | 108 | 104 | 64 | 64 | 78 |
| 1 | 4 | 128 | 128 | 128 | 0 | 19 | 96 |
| 1 | 8 | 128 | 127 | 128 | 50 | 64 | 114 |
| 1 | 16 | 127 | 125 | 125 | 72 | 77 | 109 |
| 1 | 32 | 122 | 118 | 123 | 66 | 71 | 105 |
| 1 | 64 | 115 | 115 | 116 | 72 | 74 | 92 |
| 1 | 128 | 107 | 107 | 104 | 61 | 62 | 78 |
| 4 | 4 | 128 | 128 | 128 | 0 | 1 | 11 |
| 4 | 8 | 128 | 128 | 128 | 3 | 6 | 54 |
| 4 | 16 | 125 | 123 | 125 | 48 | 59 | 98 |
| 4 | 32 | 120 | 120 | 119 | 57 | 61 | 100 |
| 4 | 64 | 114 | 113 | 115 | 65 | 68 | 93 |
| 4 | 128 | 106 | 106 | 100 | 64 | 64 | 81 |

**Primary.** At time zero and length 4, the product correction repaired 66 kinetic misclassifications with no losses on the 128 K samples. All three methods classified all 128 G samples correctly. The original K count happens to equal the pilot's count. The seeds differ and the other columns changed. The rule using a pooled variance correctly classified all 128 K samples here. A perfect finite count gives no zero-error guarantee.

**Secondary.** At time 4 and length 32 the product correction gained four K successes and lost none. For G the count was unchanged, with no switches. Pooling gained 48 K successes and lost five. In G it gained four and lost five. Pooling uses the extra flatness assumption and a different threshold, so the gain cannot be attributed to pooling alone.

**Remaining failure.** At time 4, length 4, the corrected rule found only 1 kinetic sample out of 128, and even pooling found only 11. Correcting the initial mean bias does not restore a contrast dissipated by exchanges across short blocks. The longer-block results support a multiscale study. Any adaptive choice of length based on apparent separation would need a fresh calibration and test set.

### Why pooling also works asymptotically for prescribed times

For flat matching baths the pooled rule is consistent at each prescribed time $o(N^{3/4})$ under the deterministic-time block conditions in [the snapshot proof](snapshot.md). To see this, take the $n=2B$ individual blocks of length $M$, set $X_j=\sqrt M(A_j-\mu)$, and let $P$ be the orthogonal projection off the constants in $\mathbb R^n$. The sample variance term is $\|PX\|^2/(n-1)$.

For G, stationarity and the initial one- and two-block moment limits imply $n^{-1}\sum X_j^2\to v_G$ and $n^{-1}\sum X_j\to0$ in probability, so the variance term tends to $v_G\le4\mu^2/3$. For K, the collar argument gives $X=Z+d+\varepsilon$ with independent centered interior components $Z_j$ of variance $2\mu^2+o(1)$, uniform fourth moments, and $\|\varepsilon\|/\sqrt n=o_P(1)$. Conditional on the collars, project off the span of both the constants and $d$. The loss in $\|Z\|^2$ has conditional mean at most twice the maximum component variance. This two-dimensional loss is negligible after dividing by $n$, so $\|PX\|^2/(n-1)\ge2\mu^2-o_P(1)$. The overall mean $\bar A$ tends to $\mu$ for both laws by the all-cut bound. This proves separation at threshold $3\mu^2/2$ with the plug-in mean. It does not calibrate the finite error rates.
