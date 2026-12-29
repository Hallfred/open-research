# Open research

Mathematical research projects with proofs, source comparisons and
reproducible checks. Each project keeps its results, limitations and
research history together under [problems/](problems/).

| Project | Research question | Start here |
|---|---|---|
| [EV scheduling](problems/ev/README.md) | How far ahead must a controller see to allocate every feasible charging profile? | [Working paper](problems/ev/notice-paper.typ) · [Review findings](problems/ev/review/findings.md) |
| [Honeycomb entropy](problems/honeycomb/README.md) | How tightly can we bound the growth rate of the number of matchings per vertex? | [Certified intervals](problems/honeycomb/results.md) · [Reproduction guide](problems/honeycomb/README.md) |
| [Thermal memory](problems/thermal-memory/README.md) | How long does the way a chain was prepared remain detectable at equal energy? | [Candidate proofs and checks](problems/thermal-memory/results.md) · [Source review](problems/thermal-memory/literature.md) |

## Run the checks

From the repository root, run `bash verify-ev.sh` for the EV scheduling
tests or `bash verify.sh` for the honeycomb moment calculation. The
project guides list prerequisites, optional checks and separate proofs.
Local verification alone establishes neither priority nor external acceptance.

## Research planning

- [Opportunity survey](discovery/README.md) compares ten research questions and their original sources.
- [Roadmap](docs/roadmap.md) records current priorities and stopping points.
- [Research practice](AGENTS.md) covers evidence, verification and publication.
