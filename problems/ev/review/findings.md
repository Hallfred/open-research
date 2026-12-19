# EV notice paper review register

## EV2 decision · 19 December 2026

**Retain the nine-page draft at `1547f97` and close the targeted
recheck.** The returned review requested no mathematical, implementation
or attribution corrections. F004 is the only open comparison. The paper
already limits [5] to its abstract. Human review, priority and external
acceptance remain open. The inverse results were outside the assignment.

The reviewer disclosed prior exposure to filenames, with no reported
knowledge of earlier findings or involvement in the work. The report
describes a reconstruction from individual attachments on Windows
with Python 3.13.17. It does not establish the exact attachment hashes
or the reviewer's identity. Both manuscript commands passed there.
Our local replay from the archived EV2 packet reproduced all 19 tests
and counts. Its Python and Typst sources match the working tree.

| EV2 items | Evidence checked | Decision |
|---|---|---|
| E01–E03 | Spare capacity permits a move. Saturation supplies an exchange partner. Exact witnesses force all bounds to bind. | Keep §7.1. |
| E04–E05 | The cyclic assignment depends only on the physical prefix. Zero rows and remainders preserve the correspondence. Calendar cost and expanded dispatch cost differ. | Keep §7.2 and credit [11]. |
| E06–E08 | A different input may force each decision's maximum. Residual deadlines shift back by t−1. The three histories distinguish an optional choice from forced ones. | Keep §8 and its example. |
| E09 | The oracle enumerates physical powers. The instrumented iterator checks actual reads. | Keep §8.2. |

### Mapping to EV1

The recheck used some F numbers for different passages. The original
register below determines the identifiers. Match the evidence by topic.

| Original ID | Recheck evidence | Disposition |
|---|---|---|
| F001 | F001 and F002 on both dispatch precedents | Closed. See the [source record](../literature.md#ev2-source-check). |
| F002, F003 | F003 on scheduling and the version-specific causal example | Closed. Keep the Mo v1 citation. |
| F004 | F004 on Wang et al. | Open for priority. The abstract supports the limited wording used. |
| F005, F006, F007 | F007 on reproduction, F005 on padding, F006 on the game | Closed. |
| F008, F009 | F009 on winning games, F010 on the manuscript reference | Closed. |
| F010 | F008 on boundary tests and E09 on the oracle | The earlier local mutation checks stand. The recheck did not report repeating the mutations. |

## EV1 review decision · 19 December 2026

The first round led to revision and recheck. Four AI reports arrived for
fc9e1a0. No blocking objection. Two major attribution issues, six minor
issues and two questions. No change to Theorem 1 or the dispatch rule.
Human review, priority and external acceptance remain open.

The user supplied the reports locally over the four brief paths.
The original reports remain private and uncommitted. Local backup
and checksums are in build/ev/received. The sent archive hashes are
unconfirmed. Rebuild the original assignments only from the pinned commits.

| Packet | Exposure disclosed | Result |
|---|---|---|
| Derivation | Earlier requests and filenames, no prior proof or verdict reported | Both directions derived from the statement |
| Adversarial | Aware of other assignments, read manuscript source | No mathematical gap found |
| Implementation | Aware of priority assignment, no substantive recollection reported | Counts reproduced and code supported |
| Priority | No specific prior exposure reported | Conditional support, moderate confidence |

## Cross-check of the alternative argument

The derivation uses slot weights. Total weight depends only on the aggregate
commands, so individual maximization forces every realizing schedule to
maximize each row. A surplus of losses is balanced by tying slot d with
the prefix. This cannot lower the late car's forced prefix minimum.
A surplus of gains is balanced by tying d+1 and d+2 instead, unreachable
by the early car. Distributing equal totals cyclically works because
all affected cars see every prefix slot and each count is at most k.
This supplies a distinct check on the manuscript's extra-job argument.

For visible jobs the reviewer minimizes squared residual column loads.
A path of paired differences between two assignments transfers one unit
from a surplus to a deficit. The reverse move at the minimizer gives
the inequality needed for an unseen job to make the compensating swap.
For unseen jobs their remaining-idle comparison excludes precisely the
same intermediate demand gap as §3.2. This supports existence without
independently establishing the paper's particular greedy implementation.
The adversarial report separately checked that implementation's proof.
Prior context limits any claim of complete blindness.

## Dispositions

| ID | Source | Impact | Action and local evidence |
|---|---|---|---|
| F001 | EV1-P01 | Major | Abstract and §3 credit generalized Ryser under transposition and the common-deadline priority precedent. The EV2 reviewer verified [9], §6.3, p. 117. |
| F002 | EV1-P02 | Major | §1 separates next-due-date information and storage conflicts from the sharp calendar claim. See [source checks](../literature.md#ev1-revisions). |
| F003 | EV1-P03 | Minor | §2 attributes the two-slot lower bound directly to the old profiles. |
| F004 | EV1-P04 | Question | Qualified [5] as abstract-only. Full text comparison remains open. |
| F005 | EV1-P05 | Minor | §6.1 gives the forward test command. Include scripts with any future release. No release made. |
| F006 | ADV-01 | Minor | §4.3 sorts padding separately. The extra job (3,1) must use slot 3 in profile 1. Regression passed. |
| F007 | ADV-02 | Minor | §6 specifies initialization, empty sets and separate first observations. Two (2,1) jobs confirm that disjoint first actions can win. |
| F008 | IMPL-01 | Minor | Console now reports 32,043 winning games. Same counts. |
| F009 | IMPL-02 | Minor | Module points to notice-paper.typ included in the packet. |
| F010 | IMPL-03 | Question | Local sensitivity checks below address the proposed mechanisms. No exhaustive coverage claim. |

The forward suite rejected eight single changes in temporary copies.
These tightened the deadline cutoff, reversed each subtraction in the
index separately, excluded equal keys from both queries, reversed tie
order, dropped promises or shortened either hidden interval. Moving
equal keys from one query to the other survived as expected. At equality
both index terms coincide and maximizing either count gives the same
minimum on that group.
