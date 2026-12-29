# Thermal memory research log

## 2026-12-29 · Freeze the physical question

The owner asked to pursue thermal memory after honeycomb entropy. The [three-part problem](README.md) retains the fixed-end quartic chain and the two preparations in the project plan of 29 December. The formulation was fixed before the calculations. Work is on a separate research branch based on the current main revision with the EV review intact. Derivations and implementations are AI-assisted.

The first possible pitfall is giving a kinetic preparation a Gaussian momentum of variance $T$. This supplies only $T/2$ mean energy. The target is $e(T)$, which is at least $3T/4$. The second is assigning half rather than all of each fixed wall bond. The test now checks the finite partition function against a direct weighted sum for unequal site temperatures.

## 2026-12-29 · Choose an observable before simulation

The mean energy profile is deliberately identical in the two limits. A much more sensitive test is the variance of energy in a growing block. The [candidate proof](static.md) combines a scaled virial identity with the Brascamp–Lieb inequality. Leading homogeneous pressure alone would not control fluctuations of small blocks. The argument keeps endpoint factors in products of slowly varying kernels and permits a fixed number of shrinking temperature jumps.

Local replay used Python 3.12.14 and NumPy 2.3.5. Three static tests passed. The analytic derivative of the discretized eigenvalue agreed with an independent difference estimate, and a block tilt showed the expected decrease of finite-size error. The exploratory output is recorded in [results](results.md). The repository honeycomb baseline had already passed during this session. It does not check this new project.
