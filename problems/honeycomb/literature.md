# Honeycomb sources and priority review

Search date 2026-12-18. The [catalogue statement](https://lefttosolve.com/physics/p/honeycomb-lattice-monomer-dimer-entropy)
fixes the finite brick-wall convention, units and test boxes. It is a
secondary source. We use the published hexagonal-lattice calculation for
the benchmark. Improving either rational endpoint with a proof counts as
progress here. A proof of an exact value is a separate goal.

## Examined in relevant part

- M. Abért, P. Csikvári and T. Hubai, *Matching Measure, Benjamini–Schramm
  Convergence and the Monomer–Dimer Free Energy*, J. Stat. Phys. **161**
  (2015), 16–34, [DOI](https://doi.org/10.1007/s10955-015-1309-7).
  Checked [arXiv:1405.6740](https://arxiv.org/pdf/1405.6740), Definition
  1.1, Theorems 1.2 and 2.1, Definition 3.5, Remark 3.6 and §3.1.
  Their F(L,1) has no density correction at t=1. Their μ_{2k} is our M_k.
  Page 15 prints through μ_48 including alternating zeros. The hex row
  gives 0.58170036638 with error 1.56 × 10^−9. We take the quoted
  interval as the benchmark. We did not reconstruct their Remez run.
- D.-Z. Li, J. Liu and X. Wang, *Tensor network investigation of the
  monomer-dimer model on the honeycomb lattice* (2026),
  [arXiv:2609.07899](https://arxiv.org/pdf/2609.07899). Checked the
  activity convention, VUMPS data, Eq. (11) and comparison on pp. 6–7.
  They report 0.581700366379569 ± 10^−15 per honeycomb site. The
  distinct number near 0.3878 uses the kagome normalization. The quoted
  numerical uncertainty is not a rigorous error bound. The central
  estimate is inside our candidate.
- G. H. Golub, [*Matrix Computation and the Theory of Moments*](https://web.stanford.edu/class/cme324/mmq2.pdf),
  §3, especially (3.1)–(3.2). Prescribing either endpoint and using a
  positive odd derivative to bound an integral is classical Gauss–Radau
  quadrature. The original code rounds interior nodes and retains
  derivative weights, so exactness must be rechecked after rounding.
- H. Arisue and T. Fujiwara, [*New Algorithm of the Finite Lattice Method
  for the High-temperature Expansion of the Ising Model in Three Dimensions*](https://arxiv.org/pdf/hep-lat/0209002)
  (2002), opening discussion and Eqs. (1)–(3). Subtracting smaller boxes
  in log partition functions is established practice. The Ising closed-loop
  size cutoff does not apply here. Our cutoff counts connected edge
  supports with repetitions and treats both vertical phases explicitly.

## Limited access or identified only

- O. J. Heilmann and E. H. Lieb, [*Theory of monomer-dimer systems*](https://doi.org/10.1007/BF01877590),
  Commun. Math. Phys. **25** (1972), 190–232. Bibliographic record and
  ACH's statement of the real-root bound checked. The local proof derives
  what it uses without requiring the original proof.
- S. Chung, H. Kim, S. Lee, S. Lee and S. Oh, [*Honeycomb-lattice
  monomer-dimer mixtures*](https://doi.org/10.1007/s10955-025-03535-5),
  J. Stat. Phys. **192**, 149 (2025). Publisher abstract inspected.
  It concerns finite generating functions and matching polynomials. Full
  comparison of methods and bounds remains open.
- [Colbois et al., Phys. Rev. B **104**, 024418 (2021)](https://doi.org/10.1103/PhysRevB.104.024418)
  identified through Li et al.'s comparison. Its estimate was not checked
  against the primary text.

## Scope of the conclusion

Web and arXiv searches combined honeycomb/hexagonal with monomer–dimer,
matching measure, Mayer coefficients, entropy bounds, finite lattice,
quadrature, Gauss–Radau and the numeric prefix 0.581700366. No tighter
proved interval than ACH was located in the examined sources. Search
coverage can miss tables, alternate normalisations, recent manuscripts
and unpublished calculations. The techniques have clear precedents.
Priority for these particular higher moments, the combination of methods
and this enclosure is unresolved. Next check forward citations of ACH
and Chung et al., series data under the Hosoya index and kagome ground-state
entropy, and the journal texts before any priority claim.
