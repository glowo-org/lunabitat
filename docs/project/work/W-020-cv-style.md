---
id: W-020
kind: work
title: Figures, a plainer voice and Vietnamese for the CV problems
summary: What PRs 41 and 42 did for linear algebra (D-020, D-021), for the 59 CV problems that still lack it, in batches of about five; batch 1 is done, the owner tries it before batch 2.
level: tech
status: active
links: [D-020, D-021, M-007]
updated: 2026-12-19
---
**Goal**: every CV problem has figures, the plainer voice and a Vietnamese translation. D-020 only said "CV problems as they are touched", and the note went with W-013; the owner asked for it again (2026-12-19). `warp-affine` is the only one done, and the model.

**Owner** (2026-12-19): the order below; up to 5 agents at once for this work while Fable is away (reviewers still one at a time).

**Order** (solved or not as of 2026-12-18):
1. Tier 1–2 not solved yet, easiest first, 30 problems. First batch, to try the style on CV: `contrast-stretch`, `sobel-magnitude`, `laplacian-sharpness`, `camera-projection`, `kmeans-colors`. The owner tries one or two before the next batch.
2. Tier 3, 7 problems: the longest pages, about 32,000 words in all.
3. Already solved, 22 problems: they come back only in reviews.

**Per problem** (no Fable needed; as in PR 42, with the owner's rule of 2026-12-18): an Opus 5.5 agent (high) adds figures and revises the voice; another Opus agent reviews, one reviewer at a time; a fresh one applies the review and translates. One PR per batch.

**Must not change**: the `solve` signature, constraints, conventions, `## Judging`, the Example's numbers, `gen.py`, `ref.py`, `wrong/`.

**Done**: batch 1, the five above (2026-12-19): three or four figures each, reviewed, Vietnamese, walked through the dev web. `draw.py` gained `image`, `Plane.image`, `Chart`, and `Camera(image=...)`.

**Next**: the owner tries one or two of them; then batch 2, the next five by rating: `convex-hull`, `histogram-equalization`, `template-ssd` (1300), `count-coins`, `count-text-lines` (tier 2, 1300).

**How** (dev machine, git-ignored): `data/drafts/cv-style/` holds the three briefs (`brief-revise.md`, `brief-review.md`, `brief-finish.md`) and the reviews. Five agents revise at once; one reviewer takes the problems one by one, resumed with a message each time; a fresh agent per problem applies the review and translates, with the words of `problems/TERMS.vi.md`. The orchestrator adds `reviewer:`, verifies and commits each problem.

**Learnt**:
- Pages come out at 2.5 to 3.5 times the old length, not twice: the old ones leaned on what the reader knew. The reviewers would not cut further. The owner's trial decides.
- The reviewer solving the problem from the page alone found what checks do not: an Example that cannot catch the classic mistake, a claim about speed that was not true.
