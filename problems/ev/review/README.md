# EV1 review guide for the coordinator

Review the forward notice theorem in the six-page draft frozen at
`fc9e1a0421fced5832d34f6bd54a708458e63d27`. The inverse project is parked.
The four assignments can proceed concurrently. All four reports have been received. See the [targeted recheck](recheck.md). Keep this guide and the [register](findings.md) with the coordinator.

## Dispatch

Use a separate fresh session for each assignment, preferably with different
reviewers for the two mathematical tasks. Use a blank workspace outside
the repository, without this conversation, shared memory or project files.
Give each reviewer **only their ZIP** from `build/ev/review/`. If an
interface cannot open archives, extract locally and attach just the files
inside that archive. Use the following message in each session.

> Read START.md and complete the assignment using the materials it permits.
> Return one self-contained Markdown report here. Disclose any prior
> exposure to this project before giving your verdict.

| Archive | Suitable reviewer | Contents besides START.md | Expected report |
|---|---|---|---|
| derivation.zip | Strong mathematical reasoner, fresh context | None | derivation.md |
| adversarial.zip | Skeptical mathematical referee | Manuscript PDF and source | adversarial.md |
| implementation.zip | Coding model with Python execution | Manuscript and forward Python subset | implementation.md |
| priority.zip | Researcher with public web and literature access | Manuscript PDF and source | priority.md |

The derivation is blind to the proof, not the proposed formula.
If only two reviews are possible initially, start both mathematical
assignments. Preserve the first reports unchanged before sharing findings.
A reviewer who saw the proof can still critique it. Record that exposure
and do not count the attempt as a blind derivation.

## Build and identify the packets

From the repository root with Python 3.10+, Git history containing the
snapshot and Typst 0.13.1 on PATH, run

```sh
python3 -B problems/ev/review/package.py
(cd build/ev/review && sha256sum -c SHA256SUMS)
```

The builder reads the role briefs and report instructions from Git commit
`a5a7ebc` to prevent local reports from leaking into the packets and takes the manuscript and code from the frozen
commit. Generated files are ignored by Git. Keep the distributed copies
and their checksums together. Rebuilding replaces local archives and
timestamps may change their hashes. For a revised manuscript use a
new packet ID, snapshot and output directory.

## Consolidate and stop

1. Collect the four original reports privately. Record receipt, exact
   packet and any exposure in the register. Copy each issue once with
   all corresponding reviewer IDs. Keep conflicting views visible.
2. Reproduce counterexamples and code failures. Check alleged prior
   results against primary sources and write out the reduction. Trace
   the independent derivation against each direction of the theorem.
   Inconclusive reports leave a review gap. Do not decide by majority.
3. Record an evidence-based disposition for every finding. Resolve
   blocking issues before editorial work. Narrow unsupported claims,
   fix genuine defects, rerun affected tests and record the revision.
   Keep numerical checks separate from general proof claims.
4. Send only affected passages, evidence and dependencies for one
   targeted re-review after the first reports are locked. Reopen broad
   investigation only for a new material issue. Otherwise stop when
   the proof has no unresolved substantive objection, priority wording
   is defensible, results replay and remaining limitations are explicit.

The next decision is whether to seek human feedback or prepare a venue
version. Record AI assistance and verify authorship and venue requirements
at that point. External contact or submission needs separate authorization.

## EV2 · combined targeted recheck

For the expanded nine-page draft use **build/ev/ev2/recheck.zip**
in place of the earlier seven-page recheck. The [brief](extensions.md)
covers Sections 7 and 8 and incorporates the remaining EV1 questions.
With the same tools as above run

```sh
python3 -B problems/ev/review/package_ev2.py
(cd build/ev/ev2 && sha256sum -c SHA256SUMS)
```

The packet contains the EV2 brief, the previous recheck questions,
the PDF, source and forward Python files from 1547f97, plus two diffs
limited to those source paths. They cover fc9e1a0 to 767d810 and
767d810 to 1547f97. Exclude all private reports. Reviewers should
use START.md and return their findings separately. This is a single
targeted pass. The earlier four assignments are complete.
