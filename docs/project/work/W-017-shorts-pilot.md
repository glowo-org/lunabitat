---
id: W-017
kind: work
title: Short questions (F-012), the bank goes on growing
summary: 232 short questions on 31 skills are live, all with short hints and a See why; next, after the new linear-algebra ideas, Opus writes for skills that want pictures and those the owner learns next.
level: tech
status: active
links: [F-012, M-009, F-005, D-017, D-021, W-026]
updated: 2026-12-25
---
**Goal**: F-012 option A. Serves F-005. Rules and who does what: `shorts/README.md`; format: `judge/shorts.py`; prompts: `problems/briefs/shorts-*.md`; page `/shorts`, proof sheet `/dev/shorts`; memory rules M-009.

**Done**: PRs 46 to 50, 56, 57, 59, 61, and 63 (2026-12-25: 70 questions on ten skills by GPT-6.2 Sol, two of them and one more written anew by Opus, hints, nine summaries, three widgets).

**Next, job 3 of W-026** (the owner, 2026-12-24), by Opus 5.6 now that GPT is done, where pictures help:
- learnt, without a question: `cross-correlation`, `separable-filter`, `image-moments`, `image-pyramid`, `color-segmentation`; thin: `nearest-interpolation` (4), `pixel-centres` (6), up to 8;
- what the owner learns next: `cross-product`, `elimination`, `determinant`, `matrix-inverse`, `rank-nullspace`; in CV `image-gradient`, `intensity-stretch`, `laplacian`, `homogeneous-coordinates`, `pinhole-camera`. Read production again first (solved problems, `short_reports`), over SSH, read-only.
- A skill with a concept of its name in `concepts/` needs no `_summary.py`: now also `cross-product`, `elimination`, `matrix-inverse`, `basis`, `rank-nullspace`, `orthogonal-matrix`, `gram-schmidt`.

**Under way** (2026-12-25, branch `claude/shorts-opus-1`, cut from `claude/linalg-eigen`): the first line of the list, 46 questions by two Opus authors, 8 each for `cross-correlation`, `separable-filter`, `image-pyramid`, `image-moments`, `color-segmentation`, 4 more for `nearest-interpolation`, 2 for `pixel-centres`. The briefs as sent: `data/drafts/shorts-opus-1/`. Then hints, four summaries, review, second reading; at most 3 agents.

**Models** (the owner, 2026-12-23): author and summaries Opus 5.6, high; who answers first and writes the hints Sonnet 5.6, high; reviewer and second reader Opus 5.6, xhigh. One agent, one job, one after the other. The page names only the model that wrote a question.

**To propose before the next batch**: `shorts-review.md` and `shorts-reread.md` ask for every term of a question that is not explained in it, nor in See why, nor sure to have been met (the owner could not follow `nearest-row`: "what is a descriptor?").

**What was learnt**
- A question may use only concepts its reader has met for certain; any other is left out, or explained where it stands. Blind readers who know everything do not notice such a word; one told to read as somebody who solved one problem and nothing else does.
- GPT-6.2 Sol: no wrong key in three batches. Weak: options that give the key away by their pattern, questions that do not need their skill, a thing named but never introduced (a matrix $M$, a slice, a label map).
- A second reader pays: after a review and its patch, it still found one question answerable from its own text and one with an unnamed matrix.
- Widgets look right at rest; faults come after two or three presses, at the end of a slider, or with a finger. `disabled` drops the focus.
- A `check` that measures what each option says catches a swapped key; one that tests a fixed list does not.
- An AC weeks ago does not mean the idea stuck.

**Tools** (dev machine): `problems/briefs/tools/` (`short-sheet.py`, `short-pictures.py`, `walk-shorts.mjs`, `cdp.mjs`); `data/drafts/shorts-gpt-3/` the last prompts as sent; `data/drafts/stats/` the mockups of F-013. A batch written beside other work gets a worktree and a dev server of its own (`LUNABITAT_WORKER=off`, port 5174, `web/.env` and `.venv` linked).
