---
id: W-020
kind: work
title: Figures, a plainer voice and Vietnamese for the CV problems
summary: What PRs 41 and 42 did for linear algebra (D-020, D-021), for the 59 CV problems that still lack it; waits for the owner to agree on the order and the first five.
level: tech
status: blocked
links: [D-020, D-021, M-007]
updated: 2026-12-19
---
**Goal**: every CV problem has figures, the plainer voice and a Vietnamese translation. D-020 only said "CV problems as they are touched", and the note went with W-013; the owner asked for it again (2026-12-19). `warp-affine` is the only one done, and the model.

**Waits for**: the owner's yes to the order below. Then add one line to D-020: the CV problems are done in batches, not as they are touched.

**Proposed order** (solved or not as of 2026-12-18):
1. Tier 1–2 not solved yet, easiest first, 30 problems. First batch, to try the style on CV: `contrast-stretch`, `sobel-magnitude`, `laplacian-sharpness`, `camera-projection`, `kmeans-colors`. The owner tries one or two before the next batch.
2. Tier 3, 7 problems: the longest pages, about 32,000 words in all.
3. Already solved, 22 problems: they come back only in reviews.

**Per problem** (no Fable needed; as in PR 42, with the owner's rule of 2026-12-18): an Opus 5.5 agent (high) adds figures and revises the voice; another Opus agent reviews, one reviewer at a time; a fresh one applies the review and translates. At most 3 agents at once. One PR per batch.

**Must not change**: the `solve` signature, constraints, conventions, `## Judging`, the Example's numbers, `gen.py`, `ref.py`, `wrong/`.

**Likely needed in `draw.py` first**: an image as a grid of grey pixels with its numbers, a kernel laid over it, a histogram. Look at what `warp-affine`, `best-fit-by-hand` and `Plane.matrix` already have.
