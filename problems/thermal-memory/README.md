# Thermal memory in a pinned chain

**Research question · 29 December 2026.** Can one heat equation predict a solid's macroscopic evolution after two preparations with the same energy profile? The experiment changes where the energy is initially stored, between motion and deformation. The first diagnostic is the size of energy fluctuations within blocks of sites.

**Current findings.** The [one-snapshot argument](snapshot.md) distinguishes the two preparations at a single time. With an unknown constant temperature and matching baths the candidate result reaches each deterministic time $o(N^{3/4})$. At **positive diffusive times** a separate [information bound](information.md) rules out one simple fluctuation model for almost every member of a specified family of kinetic preparations. It leaves the three macroscopic heat-law tests open.

| Read in order | What the step adds |
|---|---|
| [Equilibrium](static.md) and [certificate](certificate.md) | Same mean energy, separated variances and numerical enclosures at three temperatures |
| [Local dynamics](local.md) | A bound on cumulative heat through every cut, including the two baths |
| [Gibbs comparison](gibbs-patches.md) | Smaller flux bounds for slowly varying Gibbs data in the interior |
| [Single snapshot](snapshot.md) and [code](experiments/snapshot.py) | A decision rule independent of temperature values and conductivity |
| [Smooth tests](smooth.md) | An observable with separated laws, and a longer window for a tapered decision rule |
| [Finite-sample trial](trial.md) | Small blocks can reverse the sign of the proposed statistic |
| [Information bound](information.md) | A Gaussian fluctuation model fails at short positive diffusive times |
| [Imposed patterns](patterns.md) | Known weak temperature perturbations permit identification up to prescribed times $o(N)$ |

See [results](results.md), [research log](research-log.md) and [sources and scope](literature.md). This is an AI-assisted project. The target below extends existing heat-transport problems, with no claim of priority or external acceptance.

## Model held fixed

Take $N\ge2$, $q_0=q_{N+1}=0$ and unit masses. Set $U=V=W$ where $W(r)=r^2/2+r^4/4$. The dimensionless Hamiltonian is

$$
\mathcal H=\sum_{i=1}^N[p_i^2/2+U(q_i)]+\sum_{i=0}^N V(q_{i+1}-q_i).
$$

Site energy $E_i$ includes kinetic and pin energies and half each neighboring bond. Assign the remaining half of each wall bond to the adjoining end site. Thus $\sum_i E_i=\mathcal H$. Run Hamilton's equations. At each end add $-\gamma p\,ds+\sqrt{2\gamma T}\,dB_s$ to the momentum equation. The left and right baths use independent Brownian motions, temperatures $a,b\in[1,2]$ and fixed frictions in $[1/2,2]$ which may differ. All forcing acts at the boundaries.

Use a smooth $T_0:[0,1]\to[1,2]$ with $T_0(0)=a,T_0(1)=b$. Write $T_i=T_0(i/(N+1))$ and $e(T)$ for the bulk equilibrium energy per site.

| Preparation | Initial distribution |
|---|---|
| G, local Gibbs | Joint density proportional to $\exp(-\sum_i E_i/T_i)$ |
| K, kinetic | All $q_i=0$. Independent centred Gaussian $p_i$ with variance $2e(T_i)$ |

At fixed $N$ the two initial mean energies need not agree exactly. The matching condition is convergence of the empirical energy profile. Replacing $e(T_i)$ by $T_i$, or setting the Gaussian variance to $T_i$, changes this test.

## Three tests of one law

Find one continuous, strictly positive conductivity $\kappa$ on $[1,2]$ independent of boundary frictions, or disprove that one such function passes all three requirements. Put $K(T)=\int_1^T\kappa(v)\,dv$, using $K(T)$ for the primitive and the label K for the kinetic preparation.

1. **Steady state.** Let $J_N$ be the stationary expectation of the rightward current $j_i=-(p_i+p_{i+1})V'(q_{i+1}-q_i)/2$. Prove $NJ_N\to K(a)-K(b)$ for every fixed pair of baths. The limiting local kinetic temperature at $0<x<1$ should satisfy $K(T(x))=(1-x)K(a)+xK(b)$. Average the stationary expectations of $p_i^2$ over $\lfloor\sqrt N\rfloor$ neighboring sites near $x$.
2. **Transient from G.** At microscopic time $s=N^2t$ for every fixed $t>0$, the empirical energy against every smooth test should converge in probability to $e(T(t,x))$ integrated against that test, with $\partial_t e(T)=\partial_x(\kappa(T)\partial_xT)$, initial profile $T_0$ and Dirichlet data $a,b$.
3. **Transient from K.** Prove the same assertion from K, with the same temperature field and conductivity.

A difference at the scale of fluctuations alone does not contradict either transient requirement. For equal baths and constant matching Gibbs data, the canonical law is stationary at every size, so test 2 holds for that particular profile. The other cases and the transport scale remain open in this project.

The special steady-state question at $a=2,b=1,\gamma_L=\gamma_R=1$ is [AIM catalogue problem 228](https://github.com/MColbrook/AIM/blob/6a6d38b421740201df117e607c6d61630beb0a4d/problems/228-anharmonic-chain-fourier-law.md). That question only asks for a finite positive limit of $NJ_N$. Our three tests would imply it.

## Finite conductance

For distinct bath temperatures the [stationary calculation](stationary.md) gives a force-dependent upper bound on $J_N/(a-b)$. A [commutator argument](conductance.md) gives a positive lower bound uniform in the allowed bath parameters at **fixed size**. The explicit floor deteriorates rapidly with size. See the [results table](results.md#stationary-conductance) for the two-site case.

## Control model

Replacing both quartic potentials by quadratic ones gives a control with an [exact stationary current](harmonic-current.md), an [all-time mean comparison](harmonic.md) and [persistent fluctuations](harmonic-fluctuations.md). Its current is additive in temperatures even though the conductance stays positive as length grows. This is a useful check against misleading evidence for Fourier scaling.

## Reproduction

From the repository root, enter `problems/thermal-memory`. The first checks use Python and NumPy.

```bash
python3 -m unittest discover -s verification -t .
python3 experiments/equilibrium.py
python3 -m verification.certificate
```

The test suite covers wall energies, flux identities, the decision rule and the equilibrium certificate. The second command prints exploratory quadrature results. The third uses only Python 3.10+ with integer and rational arithmetic, including continuum quadrature and differentiation bounds.
