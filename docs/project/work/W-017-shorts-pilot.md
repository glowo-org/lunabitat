---
id: W-017
kind: work
title: Short questions (F-012), the bank goes on growing
summary: 278 short questions on 36 skills; the first 46 by Opus wait on their branch for the owner's yes to a PR; next, Opus writes for what the owner learns next.
level: tech
status: active
links: [F-012, M-009, F-005, D-017, D-021, W-026]
updated: 2026-12-25
---
**Goal**: F-012 option A. Serves F-005. Rules and who does what: `shorts/README.md`; format: `judge/shorts.py`; prompts: `problems/briefs/shorts-*.md`; page `/shorts`, proof sheet `/dev/shorts`; memory rules M-009.

**Done**: PRs 46 to 50, 56, 57, 59, 61, and 63 (2026-12-25: 70 questions on ten skills by GPT-6.2 Sol, two of them and one more written anew by Opus, hints, nine summaries, three widgets).

**Next, job 3 of W-026** (the owner, 2026-12-24), by Opus 5.6 now that GPT is done, where pictures help:
- learnt, without a question: none left of those known on 2026-12-24;
- what the owner learns next: `cross-product`, `elimination`, `determinant`, `matrix-inverse`, `rank-nullspace`; in CV `image-gradient`, `intensity-stretch`, `laplacian`, `homogeneous-coordinates`, `pinhole-camera`. Read production again first (solved problems, `short_reports`), over SSH, read-only.
- A skill with a concept of its name in `concepts/` needs no `_summary.py`: now also `cross-product`, `elimination`, `matrix-inverse`, `basis`, `rank-nullspace`, `orthogonal-matrix`, `gram-schmidt`.

**Done 2026-12-25** on the branch `claude/shorts-opus-1`: the first line of that list, 46 questions by two Opus authors, with hints, four summaries and three widgets, reviewed and read a second time, all answered through the dev web. The briefs as sent, with every report: `data/drafts/shorts-opus-1/`. **Its PR waits for the owner's yes.** The reviewers' briefs stay as they were: that a question explains every concept its reader may not have met is in `shorts/README.md`, which they read (the owner, 2026-12-25). Left as seen: `color-segmentation/rule-for-a-mixed-colour` is yellow in 6 of 12 versions, `image-pyramid/one-level-in-code` has its last line wrong in 3 of 6.

**Models** (the owner, 2026-12-23): author and summaries Opus 5.6, high; who answers first and writes the hints Sonnet 5.6, high; reviewer and second reader Opus 5.6, xhigh. One agent, one job, one after the other. The page names only the model that wrote a question.

**What was learnt**
- A question may use only concepts its reader has met for certain; any other is left out, or explained where it stands. Blind readers who know everything do not notice such a word; one told to read as somebody who solved one problem and nothing else does.
- GPT-6.2 Sol: no wrong key in three batches. Weak: options that give the key away by their pattern, questions that do not need their skill, a thing named but never introduced (a matrix $M$, a slice, a label map).
- A second reader pays: after a review and its patch, it still found one question answerable from its own text and one with an unnamed matrix.
- Widgets look right at rest; faults come after two or three presses, at the end of a slider, or with a finger. `disabled` drops the focus.
- A `check` that measures what each option says catches a swapped key; one that tests a fixed list does not.
- An AC weeks ago does not mean the idea stuck.

**Tools** (dev machine): `problems/briefs/tools/` (`short-sheet.py`, `short-pictures.py`, `walk-shorts.mjs`, `cdp.mjs`); `data/drafts/shorts-gpt-3/` the last prompts as sent; `data/drafts/stats/` the mockups of F-013. A batch written beside other work gets a worktree and a dev server of its own (`LUNABITAT_WORKER=off`, port 5174, `web/.env` and `.venv` linked).
