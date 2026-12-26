---
id: W-021
kind: work
title: The CV problems made short, with a figure, concepts and Vietnamese (D-022)
summary: All 59 CV problems are short, with a figure, concepts and Vietnamese; the last 44 are on the branch claude/cv-short, on their way to a PR.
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

**Done on the branch `claude/cv-short`** (2026-12-26, one night): the other 44, in eight batches, each written by one agent, reviewed by a fresh one, corrected and translated by the first; one commit per problem; 12 new concepts. Verified: every problem, every page in both languages, all walked on the dev web but `unet-segmentation`, whose last step needs the paid grader. Prompts, reviews, reports, what was found on the way: `data/drafts/cv-short/` (`agents.txt`, `findings.md`), the pages as they were in `before/` and `*.main.md`.

**Next**: the PR (the owner said yes, 2026-12-26), with the five tests of IS-004 in it. When merged, this item goes. Smaller findings on tests, not in IS-004: `data/drafts/cv-short/findings.md`.

Small facts left alone: some points of `ransac-line` lie just outside [0, 100] (-0.44 to 100.9), as the noise of `template-ssd` just outside [0, 1]. `/home/glowo/Programming/lunabitat-nhap/` holds a first attempt the owner set aside: take nothing from it, and do not name it to agents.
