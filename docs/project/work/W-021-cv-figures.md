---
id: W-021
kind: work
title: Figures, a plainer voice and Vietnamese for the CV problems, with the briefs of PR 42
summary: The 59 CV problems that lack what PRs 41 and 42 gave linear algebra (D-020, D-021), in batches of five, with the same briefs and the same process; the first ten are done and wait for the owner.
level: tech
status: blocked
links: [D-020, D-021, M-007]
updated: 2026-12-19
---
**Goal**: every CV problem has figures, the plainer voice and a Vietnamese translation. `warp-affine` is the only one done.

**Briefs** (the owner, 2026-12-19: those of PR 42, not new ones): `problems/briefs/revise.md`, `revise-review.md` and `revise-prompts.md`, used as they are. For a tier-2 problem the prompt adds one sentence: it is an open problem, so no number of `ref.py` in the text or a figure (told to the owner).

**Process of PR 42**: Opus 5.5, effort high. One agent does phase 1; a fresh agent reviews, reviewers one at a time; the agent of phase 1 does phase 2, the review's findings and then Vietnamese (the owner, 2026-12-19). Up to 5 agents at once while Fable is away (the owner, 2026-12-19).

**To propose to the owner after these ten**: the helpers the agents ask for in `judge/draw.py` (`data/drafts/briefs-pr42/draw-wishes.md`), nothing added yet. Pages come out longer than the brief's "about the same length".

**Order** (solved or not as of 2026-12-18): tier 1-2 not solved yet, easiest first (30), then tier 3 (7), then those already solved (22).
1. `contrast-stretch`, `sobel-magnitude`, `laplacian-sharpness`, `camera-projection`, `kmeans-colors`
2. `histogram-equalization`, `template-ssd`, `convex-hull`, `count-coins`, `count-text-lines`

**Done** (2026-12-19): both batches, each page reviewed, corrected and translated by the agent that wrote it, and walked through the dev web; branch `claude/cv-figures`, not pushed. `gen.py`, `ref.py`, `wrong/` and `judge/` are as on `main`.

**Waits for the owner**: do the ten pass? Then the PR, and what to do with PR #51. Points to settle with them: `data/drafts/briefs-pr42/for-the-owner.md`. Next would be batch 3: `image-shift`, `bilinear-resize`, `ssim`, `classify-shapes`, `ransac-line`.
