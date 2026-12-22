---
id: W-021
kind: work
title: Figures, a plainer voice and Vietnamese for the CV problems, with the briefs of PR 42
summary: What PRs 41 and 42 gave linear algebra (D-020, D-021), for the CV problems, in batches of five with the same briefs and process; fifteen of 59 are done on a branch and wait in a PR for the owner to merge.
level: tech
status: blocked
links: [D-020, D-021, D-022, M-007]
updated: 2026-12-22
---
**Goal**: every CV problem has figures, the plainer voice and a Vietnamese translation. `warp-affine` had them before.

**Briefs**: `problems/briefs/revise.md`, `revise-review.md` and `revise-prompts.md`, **used word for word** (the owner, 2026-12-19); for these CV problems `shorten.md` replaces them since 2026-12-22 (below). Fill in the branch and the scratchpad, write the filled copies into the session's scratchpad, and change nothing else; propose first, then wait. For a tier-2 problem the prompt adds one sentence: it is an open problem, so no number of `ref.py` in the text or a figure (told to the owner).

**Process** (PR 42): Opus 5.5, effort high. One agent does phase 1; a fresh agent reviews, reviewers one at a time; the orchestrator sends the review to the agent of phase 1, which applies it and translates (the owner, 2026-12-19). Then the orchestrator reads the Vietnamese page, adds `reviewer: Opus 5.5`, runs verify, commits one problem per commit, and walks the batch with `web/scripts/e2e-problems.mjs`. Five agents at once were allowed only while Fable was away; the default is 3 again.

**Done** (2026-12-19), branch `claude/cv-figures`, **pushed with a PR on the owner's word (2026-12-22, night)**; `gen.py`, `ref.py`, `wrong/` and `judge/` are as on `main`:
1. `contrast-stretch`, `sobel-magnitude`, `laplacian-sharpness`, `camera-projection`, `kmeans-colors`
2. `histogram-equalization`, `template-ssd`, `convex-hull`, `count-coins`, `count-text-lines`

**The owner judged two of them (2026-12-22)**: `contrast-stretch` and `convex-hull` explain and draw the prerequisites at length and bury the lesson; the text on `main` is precise and enough, given a figure of the lesson. Their direction is D-022; the pilot on these two is W-022. They approved the pilot the same day: the other eight are redone with `problems/briefs/shorten.md`, and so is batch 3, once they say go. The cause was the brief: written for linear algebra, where the concept is the lesson, and AUTHORING §2 never says what the learner already knows.

**The other eight are done** (2026-12-22, evening; the owner said go without seeing the list of lessons first), with `shorten.md` as it is, in two batches, one reviewer each. The pilot's prompts quote the owner on each problem; here the orchestrator named the lesson instead. Words against `main`, one figure each: `sobel-magnitude` 209 (1.42), `laplacian-sharpness` 200 (1.37), `histogram-equalization` 192 (1.31), `camera-projection` 208 (1.42), `kmeans-colors` 860 (0.77), `template-ssd` 247 (1.50), `count-coins` 228 (1.38), `count-text-lines` 247 (1.29). New concepts: `cross-correlation`, `variance`, `rigid-transform`, `convolution-theorem`, `connected-components`, `float-precision`. `count-text-lines` links none.

**The owner's finding (2026-12-22, evening)**: `sobel-magnitude` named the kernel and cross-correlation without a link, though that is its clearest prerequisite. The cause: `skills:` holds what a problem teaches and what it only uses, and verify, the web and the orchestrator's prompts took all of it for the lesson. Now `assumes: [id]` in a `problem.md` says which of its skills another problem teaches; their concepts are linked and open. Done for `sobel-magnitude`. **The owner agreed the same evening** to the rest, done: `count-coins` assumes `connected-components` and `template-ssd` `integral-image` (`convolution-theorem` stays shut); three new concepts, `histogram`, `broadcasting`, `homogeneous-coordinates`, linked by `histogram-equalization`, `kmeans-colors`, `camera-projection`; one sentence on it in `shorten.md`.

**Finding the concepts there are** (the owner agreed, 2026-12-22; done): `judge.py concept-catalog` prints one line per concept; `shorten.md` has the writer use what exists and report what is missing, `shorten-review.md` has the reviewer look for two concepts with one meaning and for one the page forgot. First used in batch 3.

**Searching them** (the owner agreed, 2026-12-22, night; done): `concept-catalog <words…>` searches names, other names (`ALSO` in the file), text and skill, prints the hits in full and the rest as ids; `--page <slug>` lists the concepts a page names and does not link. **The bank's working language is English**: search, `ALSO` and everything written for agents; Vietnamese is only what the learner reads. `judge.py concept <id>` prints one in full; the writer reads it before linking (the agents had done so by themselves, but nothing told them where). For batch 3 the scan names: `image-shift` `convolution-theorem`; `bilinear-resize` `clip`, `pixel-centres`; `ssim` `variance`, `integral-image`, `cross-correlation` (as "filter"); `classify-shapes` `transforms-2d` (as "rotation"); `ransac-line` none.

**Few links** (the owner, 2026-12-22, night): a page links the few concepts that matter most, those the learner must have for its lesson; a hard problem does not link what an 800 one teaches. `--page` is a hint, not a list to link.

**Batch 3 is done** (2026-12-22, night), with the changed `shorten.md`; these five had never been revised, so they gained a figure and the Vietnamese. Words against `main`, links: `image-shift` 240 (1.50), `fourier-transform`; `bilinear-resize` 256 (1.25), `pixel-centres`; `ssim` 279 (1.38), `variance`, `covariance`; `classify-shapes` 161 (1.17), none; `ransac-line` 265 (1.32), `least-squares`, `principal-direction`. New: `fourier-transform`, `covariance`, `principal-direction`, `least-squares`. The orchestrator had first allowed one link per page; the owner asked why, and the reviewer judged them anew. In a prompt, propose the links and leave the number to the brief. **They wait for the owner to look.**

**Checkpoint problems**: the owner did not read them for D-022, since later pages need a submission, but said their findings may guide a fix there too (2026-12-22). `shorten.md` is written for one-page problems: propose how before touching one.

**Next, once the owner has seen these**: the other tier 1-2 problems the owner has not solved, easiest first, then tier 3 (7), those already solved (22). The page scan finds `least-squares` named on eight more pages.

**Asked the owner on 2026-12-19, no answer yet** (nothing of it is done; my proposal in brackets):
1. PR #51, a first attempt at these ten with other briefs, is still open [close it]. It must not be merged. The owner had it set aside so that agents do not read it: `/home/glowo/Programming/lunabitat-nhap/cv-lan-1/` (pages, tests, `draw.py` helpers, a term list, a git bundle). Take nothing from it unless the owner says so.
2. "pixel" or "điểm ảnh": the older pages mostly say "điểm ảnh" (440 against 99), these ten "pixel" [as the older pages; the approved pilot and `shorten.md` say "điểm ảnh"]. Also open: phân vùng / phân đoạn ảnh, biểu đồ tần suất / histogram, xanh lá / xanh lục, ma trận nội tham số, tiền cảnh.
3. Helpers that several agents lacked in `judge/draw.py`: an image as grey cells, a picture with many pixels, a histogram, a chart with two scales, a window frame over cells [add them before batch 3, as was done during PR 42]. Full list: `data/drafts/briefs-pr42/draw-wishes.md`. From the eight: a caption of `row(...)` that wraps needs about 19 px between its lines, `Space.camera` an option without the small triangle, verify a check for words cut off at the edge of a drawing, and `verify <slug>` only that problem's complaints.
4. `histogram-equalization`: no test catches `np.round`, which the page warns of (run again by the reviewer: it passes all 9) [add `[[10, 20, 30, 30, 30, 30, 30]]` and a wrong solution].
5. `count-coins`: an image can hold no coin, and Otsu, which the Note points to, then counts wrong. The shortened page has the sentence, as a question in its Note (the reviewer: 17/20, 26/30 and 36/40 with Otsu alone); tell the owner.

**Told the owner, no decision asked**: eight short pages are 2 to 4.1 times as long as before without captions (`warp-affine`, which they approved, 3.25), though the brief says "about the same length"; none has a widget. Small facts left alone: the noise takes some template values of `template-ssd` just outside [0, 1]; the "15 to 20 times slower" in the Note of `kmeans-colors` was measured at about 12.
