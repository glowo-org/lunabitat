---
id: W-021
kind: work
title: The CV problems made short, with a figure, concepts and Vietnamese (D-022)
summary: Fifteen of 59 CV problems are done and on main (PR 52); the other 44 are under way since 2026-12-26, on the branch claude/cv-short, before any new problem (W-026).
level: tech
status: active
links: [D-020, D-021, D-022, F-014, M-007, W-026]
updated: 2026-12-26
---
**Goal**: every CV problem is short, about its own lesson, with a figure of it, its prerequisites as concepts, and Vietnamese. `warp-affine` has figures and Vietnamese from before, not shortened.

**Done, on `main`** (PR 52): `contrast-stretch`, `convex-hull` (the pilot, approved), `sobel-magnitude`, `laplacian-sharpness`, `histogram-equalization`, `camera-projection`, `kmeans-colors`, `template-ssd`, `count-coins`, `count-text-lines`, `image-shift`, `bilinear-resize`, `ssim`, `classify-shapes`, `ransac-line`. The owner merged them, and on 2026-12-26 asked for the other 44.

**How** (all approved, 2026-12-22): `problems/briefs/shorten.md`, `shorten-review.md`, `shorten-prompts.md`; the process and the changes since are in the README there. What the prompts taught:
- Name the lesson of each problem in the prompt; propose the links, and leave their number to the brief (usually one to three). One link per page, decided beforehand, was too strict: the owner asked why.
- `skills:` holds what a problem teaches and what it only uses. The second kind is a prerequisite: link it, `assumes: [id]`.
- A pipeline on photos, judged by a share of right answers: "it is an open problem, no number of `ref.py` in the text or a figure".
- A claim about how something works in a prompt gets copied into a page: check it first (two were wrong, on homogeneous coordinates and on RANSAC; writer and reviewer caught them).
- Afterwards: read the Vietnamese ("hãy tìm", not "hãy cho"; "toạ độ"; "điểm ảnh"), add `reviewer:`, verify, `e2e-problems.mjs`, press every link signed out, one commit per problem.

**Under way** (branch `claude/cv-short`, cut from `claude/roadmaps`; prompts, reports and state in `data/drafts/cv-short/`, `agents.txt` first): 15 problems without training that the owner has not solved, easiest first, with `shorten.md` in batches of five; then the seven that train a model, with `shorten-steps.md` where they have checkpoints (all but `mlp-backprop`); then the 22 already solved. At most 5 agents at once for this work (the owner, 2026-12-26; 3 elsewhere), one reviewer at a time. Commits stay here until the owner says push.

**Asked, no answer yet** (my proposal in brackets):
0. To ask before the next batch: `shorten.md` still says that what a much easier problem teaches is named without a link; the owner's word on `rows-and-transposes` suggests an exception for what the page says one needs to know [add it].
1. `histogram-equalization`: no test catches `np.round`, which the page warns of; it passes all 9 [add `[[10, 20, 30, 30, 30, 30, 30]]` and a wrong solution].
2. Helpers for `judge/draw.py` and verify that agents asked for [add them before the next batch]: a pixel array as an embedded picture and as grey cells, a histogram, a chart with two scales; a wrapped caption of `row(...)` needs about 19 px between its lines; `Space.camera` without the small triangle; `Plane.place` telling when every spot is bad; a check for words cut off at the edge of a drawing; `verify <slug>` printing only that problem's complaints. Full list: `data/drafts/briefs-pr42/draw-wishes.md`.

Small facts left alone: some points of `ransac-line` lie just outside [0, 100] (-0.44 to 100.9), as the noise of `template-ssd` just outside [0, 1]. `/home/glowo/Programming/lunabitat-nhap/` holds a first attempt the owner set aside: take nothing from it, and do not name it to agents.
