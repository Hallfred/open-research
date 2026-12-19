# EV1 review decision · 19 December 2026

**Revise and recheck the changes.** All four AI reports received for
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
| F001 | EV1-P01 | Major | Abstract and §3 credit generalized Ryser under transposition and the common-deadline priority precedent. Recheck [9] against full chapter. |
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

**Next decision.** Use the [targeted recheck](recheck.md) once.
Resolve source uncertainty or narrow attribution before circulation.
Keep the inverse project parked. Reopen research only for material
evidence against the proof or contribution.
