# Hydraulic Atlas v0.1

From this directory run `python atlas.py`, then open
`output/Hydraulic-Atlas.html` in a browser. The catalogue and graphics
work offline. Source links open online. The default export is ignored
by Git. To preserve a previous run, specify a different directory with
`--out`.

## What to look at

1. Switch between **Zero drop** and **Positive drop**. An open jet and an open runner can match when their inlet and outlet static pressures equal ambient. Asking for a positive static drop at the same time creates a contradiction by definition. It says nothing about how much kinetic energy the runner could extract.
2. Select **Twin feeds**. Try DG. The two orders DG and GD have one graph here. The grammar does not record azimuth. If installation location matters, this equivalence must be revisited.
3. Try **Missing outlet**. The receiver type is unknown. That row is distinct from a demonstrated clash.
4. Choose **Show all**, then filter or search for R1. Export the displayed subset as JSON. All forms include their directed edges, declaration, evidence state, reasons and original orderings.

## Sensitivity to the admission rule

Relaxing one admission rule increases the number of logically consistent specified forms from 64 to 120, an increase of 87.5%. If an annular guide occupies the full ring, two co-located feeds cannot include it. Permitting overlap adds seven unordered pairs of filled feeds. Each has two pressure tags and four path labels. All 56 extra forms follow from that choice alone.

This sensitivity is a warning about interpreting architecture counts. The next useful refinement would record the axial location and physical coverage of each admission module. Distinct rings, a single ring with two sectors and a pair of feed labels describing the same hardware should be separable. No CFD, optimizer or efficiency ranking is justified here.

## Reproduce

Use Python 3.10 or later. No packages are needed. The first command uses a temporary directory. The second writes a separate export. Run both from this directory.

~~~sh
python -m unittest -v test_atlas
python atlas.py --out output/replay
~~~

The deterministic data products are **encodings.csv** (one row for every ordered description), **catalogue.json** (one graph per distinct code) and **Hydraulic-Atlas.html**. The run manifest includes elapsed time, traced Python allocations, source and product hashes, platform and UTC completion. Manifest timing and date vary. Compare the three product hashes. Use the source files with LF line endings to match the source hashes.

The catalogue contains 960 distinct forms, obtained from 5 single feeds and 15 unordered pairs times 2 interfaces, 2 pressure tags, 4 routes and 3 receivers. The matrix partitions 480 under each pressure setting. The full encoding list has 1,440 rows. Of these, 1,296 have a conflict, 72 need an outlet declaration and 72 pass. Collapsing order removes 8 duplicates among the passing codes. The pending cases yield 64 additional distinct forms. Rules overlap in 824 raw rows.

A direct positive list in the tests checks every classification from the opposite direction. The test suite also checks graph reachability, feed reversal, all reason counts, speed conversions and identical repeated exports. See [protocol.md](protocol.md) for assumptions, notation and the proposed future benchmark.

## Comparisons kept outside the generator

These examples only check whether the vocabulary can describe aspects of familiar machines. A correspondence is partial. There is no benchmark score.

| Example | Descriptors the catalogue can illustrate | Important missing information |
|---|---|---|
| Pelton | J-O-Z-3-C and JJ-O-Z-3-C illustrate one or two atmospheric jets at a bucket runner | Jet count beyond two, deflection, bucket spacing, speed ratio and interference |
| Cross-flow | J-O-Z-4-C illustrates two passes of an exposed runner | Jet shape, guide shape, angular extent and inter-pass conditions |
| Kaplan | A-F-P-1-D illustrates an annular guide and an axial runner with a filled outlet | Pitch and wicket gate control, hub design and actual pressure distribution |
| Francis | A-F-P-2-D illustrates an annular guide and an inward-to-axial route | Specific geometry, swirl, loading and draft-tube recovery |

### Source review, 29 December 2026

- [US Department of Energy, Types of Hydropower Turbines](https://www.energy.gov/cmei/water/types-hydropower-turbines). Agency overview read for the family comparisons, including jet discharge and the two passes of a cross-flow turbine. The codes above are illustrative interpretations.
- [Trivedi, Cervantes and Dahlhaug (2016), Energies 9, 74](https://doi.org/10.3390/en9020074). Full text consulted at §2, Table 1 and Eq. 1. The two Francis-99 records supply head, discharge and speed in the unit check. Using the article's g of 9.82 m/s² and 375 rpm gives 0.07332 for prototype N_QE, consistent with its reported 0.073. Multiplying by 2π gives the angular-speed convention, about 0.46068. No empirical performance is inferred. A single family cannot validate rediscovery across families.
- [NTNU Waterpower Laboratory](https://www.ntnu.edu/hydrocen/laboratories). Facilities description consulted. The rigs are context only. No data access, participation, endorsement or laboratory validation is implied.
- [Epple, Durst and Delgado (2011)](https://cris.fau.de/publications/113188284/). Institutional abstract consulted. A derivation of relationships among speed, diameter and geometry is not a completeness result for this grammar.
- [Brekke, Hydraulic Turbines (2015), NTNU](https://www.ntnu.no/documents/381182060/1267681377/HYDRAULIC%2BTURBINES_Hermod%2BBrekke%2B-%2B2015.pdf). Indexed speed-number passages only. Keep the definitions and reference operating conditions explicit before comparing datasets.

A complete engineering literature search, patent review and multi-family held-out dataset remain outstanding. No novelty assessment is made.
