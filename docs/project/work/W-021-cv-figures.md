---
id: W-021
kind: work
title: Figures, a plainer voice and Vietnamese for the CV problems, with the briefs of PR 42
summary: What PRs 41 and 42 gave linear algebra (D-020, D-021), for the CV problems, in batches of five with the same briefs and process; ten of 59 are done on a branch and wait for the owner to look, no PR yet.
level: tech
status: blocked
links: [D-020, D-021, D-022, M-007]
updated: 2026-12-22
---
**Goal**: every CV problem has figures, the plainer voice and a Vietnamese translation. `warp-affine` had them before.

**Briefs**: `problems/briefs/revise.md`, `revise-review.md` and `revise-prompts.md`, **used word for word** (the owner, 2026-12-19). Fill in the branch and the scratchpad, write the filled copies into the session's scratchpad, and change nothing else; propose first, then wait. For a tier-2 problem the prompt adds one sentence: it is an open problem, so no number of `ref.py` in the text or a figure (told to the owner).

**Process** (PR 42): Opus 5.5, effort high. One agent does phase 1; a fresh agent reviews, reviewers one at a time; the orchestrator sends the review to the agent of phase 1, which applies it and translates (the owner, 2026-12-19). Then the orchestrator reads the Vietnamese page, adds `reviewer: Opus 5.5`, runs verify, commits one problem per commit, and walks the batch with `web/scripts/e2e-problems.mjs`. Five agents at once were allowed only while Fable was away; the default is 3 again.

**Done** (2026-12-19), branch `claude/cv-figures`, not pushed, **the owner said no PR yet (2026-12-21)**; `gen.py`, `ref.py`, `wrong/` and `judge/` are as on `main`:
1. `contrast-stretch`, `sobel-magnitude`, `laplacian-sharpness`, `camera-projection`, `kmeans-colors`
2. `histogram-equalization`, `template-ssd`, `convex-hull`, `count-coins`, `count-text-lines`

**The owner judged two of them (2026-12-22)**: `contrast-stretch` and `convex-hull` explain and draw the prerequisites at length and bury the lesson; the text on `main` is precise and enough, given a figure of the lesson. Their direction is D-022 (proposed). Until they answer: change no page, start no batch 3. Then: a pilot on these two, starting from the text on `main`; figures of a prerequisite (`between_positions`, `turns`) move to its concept. A new brief only once they approve the pilot. The cause was the brief: written for linear algebra, where the concept is the lesson, and AUTHORING §2 never says what the learner already knows.

**Next, only after the owner has judged these ten**: batch 3, `image-shift`, `bilinear-resize`, `ssim`, `classify-shapes`, `ransac-line`; then the other tier 1-2 problems the owner has not solved, easiest first, tier 3 (7), those already solved (22).

**Asked the owner on 2026-12-19, no answer yet** (nothing of it is done; my proposal in brackets):
1. PR #51, a first attempt at these ten with other briefs, is still open [close it]. It must not be merged. The owner had it set aside so that agents do not read it: `/home/glowo/Programming/lunabitat-nhap/cv-lan-1/` (pages, tests, `draw.py` helpers, a term list, a git bundle). Take nothing from it unless the owner says so.
2. "pixel" or "điểm ảnh": the older pages mostly say "điểm ảnh" (440 against 99), these ten "pixel" [as the older pages]. Also open: phân vùng / phân đoạn ảnh, biểu đồ tần suất / histogram, xanh lá / xanh lục, ma trận nội tham số, tiền cảnh.
3. Helpers that several agents lacked in `judge/draw.py`: an image as grey cells, a picture with many pixels, a histogram, a chart with two scales, a window frame over cells [add them before batch 3, as was done during PR 42]. Full list: `data/drafts/briefs-pr42/draw-wishes.md`.
4. `histogram-equalization`: no test catches `np.round`, which the page warns of [add `[[10, 20, 30, 30, 30, 30, 30]]` and a wrong solution].
5. `count-coins`: an image can hold no coin, and Otsu, which the Note points to, then counts wrong; the page does not say so [one sentence].

**Told the owner, no decision asked**: eight short pages are 2 to 4.1 times as long as before without captions (`warp-affine`, which they approved, 3.25), though the brief says "about the same length"; none has a widget. Small facts left alone: the noise takes some template values of `template-ssd` just outside [0, 1]; the "15 to 20 times slower" in the Note of `kmeans-colors` was measured at about 12.
