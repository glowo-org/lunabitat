---
id: W-026
kind: work
title: What the owner wants next, in order (2026-12-24)
summary: Job 1 (22 linear-algebra problems short) is on the site; next is job 2, widening linear algebra to eigen, SVD and PCA, starting with ideas by Fable; then Shorts by Opus, then roadmaps for the other subjects.
level: tech
status: active
links: [W-017, W-021, D-016, D-019, D-022, F-010, F-015]
updated: 2026-12-25
---
Set by the owner on 2026-12-24, in this order; on 2026-12-25, before a compaction: "go on with W-026". Tell the owner which brief is used before each batch; ask before pushing. **Back to 3 agents at once** (the 8 were for the 22 problems), one reviewer at a time. Branch for job 2: `claude/linalg-eigen` (local, from `main` with PRs 62 and 63).

1. **Done** (PR 62, merged 2026-12-25): every linear-algebra problem is short, with concepts, hints and new Vietnamese. **Check first in the next session** that the deploy went through (`gh run list --branch main`): it was running.
2. **NEXT: widen linear algebra.** The blocks `eigen` (`eigenpairs`, `diagonalization`, `symmetric-eigen`, `quadratic-forms`, `power-iteration`), `svd` (`svd`, `low-rank-approximation`, `pseudo-inverse`, `svd-least-squares`, `condition-number`) and `pca` (`covariance-matrix`, `pca`, `whitening`) have no problem of their own but for `svd-least-squares` (two of CV), and no gate.
   1. **Running since 2026-12-25**: one Fable 5.2 agent (high) proposes ideas with `problems/briefs/ideas.md`, the words of blocks 4 and 5 (as sent now: `data/drafts/blocks-6-8/ideas-brief.md`; its list comes to `ideas-blocks-6-8.md` beside it; if that file is missing, the agent was cut off: send it again). It reads the syllabus, the catalog and the finished problems, so that nothing is taught twice. `least-squares-gate` ends with a bridge to *Eigenvalues and eigenvectors* that names no first problem.
   2. The orchestrator looks them through and shows them to the owner in Vietnamese, without the solutions; **the owner picks**.
   3. Before composing, propose what `problems/briefs/compose.md` lacks (it is older than D-022): one lesson a page and the length of the finished problems; the opening with one goal; what it assumes linked, concepts written beside; hints by another agent after the review; what a gate may not have; 3D figures checked with numbers. Wait for a yes.
   4. Fable composes, Opus (xhigh) reviews, a fresh Opus agent (high) applies and translates, Sonnet (high) writes hints, Opus (xhigh) reviews them. A small batch first.
3. **More Shorts** by Opus (W-017): GPT's part is done, so this may start; the owner put it after job 2.
4. **Propose roadmaps** (blocks and skills, `problems/SYLLABUS.md`) for signals and systems, calculus, ML, probability and statistics: a proposal in the owner's language, by D-016 (what CV needs comes first), then their choice. **With it, look through `problems/syllabus/cv.md`** for skills or blocks that belong to ML or another subject. To look at first: the block `learning` (`linear-classifier`, `backprop`, `training-loop`, `generalization`), `kmeans`, the scores of `evaluation` (ML); the block `frequency`, `cross-correlation`, `separable-filter` (signals). Precedent: `least-squares`, `svd-least-squares` and `pca` moved from CV to `linalg` with their ids, and the CV problems that train them count in both.

**Waits for the owner** (asked 2026-12-25, no answer yet, nothing hangs on it)
- Three lines for the approved briefs, learnt from the 22 problems: (a) `shorten-steps.md` and its review: 3D figures were seen from behind in four problems, which shows a left-hand rule: check the side with numbers (`draw.View(turn, tilt).page`); (b) `shorten-steps.md`: writers cut briefs to a third and the method with them: two thirds is the aim, and a step nobody can start is worse than one sentence too many; (c) `problem-hints.md`: every batch had one or two hints whose honest answer led to a wrong result or a longer road, or that said what `after.md` says: answer each like a learner, on several variants. The prompt for a gate (`data/drafts/linalg-batch-7/1-*.md`, model `problems/vectors-gate/`) goes into `problems/briefs/` with them.
- Branches that can go on their word: every merged `claude/*` and `gpt/*` on GitHub and here (`claude/linalg-last-four` too: its four problems are on `main` in their short form).

**Remarks on the gates** come when the owner takes one: then all five change alike.

**Tools of the last job** (dev machine, git-ignored): `data/drafts/linalg-batch-<n>/` the prompts as sent, `agents.txt` in `-1/` who did what; `data/drafts/tools/`: `split-review.py` (a report from the transcript, one file per problem), `brief-sheet.py` (briefs without the pages after), `scan-pages.mjs` (every page for broken formulas), `terms.py` and `one-word.py` (Vietnamese terms), `verify-parts.sh`. To mend some day: `proof-sheet.mjs` takes a picture before the fonts are there now and then, and starts a browser for every page.
