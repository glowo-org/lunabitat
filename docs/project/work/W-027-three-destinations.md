---
id: W-027
kind: work
title: New maps for three destinations, and the bank moved to them
summary: The owner has approved the new maps and the roadmap page; the maps, the code without tiers and the bank move over on this branch, in one release.
level: tech
status: active
links: [D-024, D-025, D-026, D-027, D-030, F-010, W-026]
updated: 2026-12-26
---
What the owner decided: D-025 (three destinations, seven foundations, Bits & Bobs), D-026 (no tiers), D-027 (stages, blocks, skills; names of their own). Its place in the order: W-026, jobs 1 and 2.

**Round 1 is back** (2026-12-26): Opus 54 stages, 131 blocks, 519 skills (333 in core stages, 24 branch stages); Fable 45, 134, 543 (409 core, 14 branches). No errors in either. Everything in `data/drafts/maps-1/` (git-ignored): the brief, the checker, both sets, `path.md` and `notes.md` of each, `hai-ban-do.html` (side by side, sent to the owner).
- *They agree*: foundations in thin slices just before use; the way winds between subjects and reaches RL first; research craft as a stage of its own; branches only once chosen; tools, trees and support vector machines left out.
- *Opus is better in*: branches on every subject (Fable leaves linear algebra and ML without), rewards for image generators in the core (the owner counts them among large models; Fable makes them a branch behind stochastic calculus), vision-language models in the core, video and world models, what research works on this year.
- *Fable is better in*: the core of the foundations, cut finer and with everything one practises (transposes, orthogonal matrices, integrals), standard names one can look up, pretrained representations before detection, inverse problems.
- *Neither has*: the classical image analysis of today's bank (thresholds, morphology, connected components, integral image, Hough, shape): 11 problems train nothing else; with the NumPy skills, 28 skills of today have no place, among them 12 with 90 short questions. Nor what a master's course may take for granted though no destination uses it (trees, support vector machines, recurrent networks, learning theory in Fable's).

**The owner's choice** (2026-12-26): no second round. Stages and branches after Opus, core skills and names after Fable; what neither has and is worth keeping goes to Bits & Bobs (D-025).

**Agreed when the subjects were chosen** (2026-12-25), to hold the merged maps against: blocks, not subjects, for sampling and Monte Carlo, Markov chains and latent variables (probability), differential equations and constraints (calculus); the basics of RL belong to the RL destination; left out are control theory, game theory, measure theory and graphs.

**Round 2 is done** (2026-12-26): merged by one Opus agent, reviewed and corrected by another; **the result is `data/drafts/maps-2/final/`** (git-ignored: ten maps, `bits-and-bobs.md`, `path.md`, `from-today.json`; `check.py` there; reports beside it). 32 core stages with 363 skills, 24 branches with 191, Bits & Bobs with 44 in 9 groups. RL is reached after 19 skills, CV after 34, generative modeling after 124. Nothing on the ten maps builds on Bits & Bobs. All 116 used skills have an heir; `from-today.json` also has a key `problems`, to be read before the table: 13 problems that the table alone would tag wrongly. Seven of eight gates fit a new block exactly; `linear-systems-gate` lacks a step for `column-space-and-rank`; `pca-gate` and its four practice problems move to `probability` (`subject:`, and a page that speaks of linear algebra); `vectors-gate` and `orthogonality-gate` name old titles.

**The owner approved the maps and D-030 A (2026-12-26)**: with seven skills out of the core (`normalizing-flows`, `posterior-collapse`, `losses-as-likelihoods`, `log-density-along-a-flow`, `wiener-filter`, `best-of-n-policy`, `diffusion-inversion`; where each goes: `report-review.md`) and four added (the natural gradient in `deep-learning/5`; graph networks, Gaussian processes, t-SNE and UMAP in Bits & Bobs). `cv/6` stays, `cv/3` stays core. Later the same day the owner put `diffusion-inversion`, first dropped, into Bits & Bobs (a group of its own, `inverting-a-generator`).

**Under way**, on this branch, one release at the end (briefs and state: `data/drafts/move/`):
1. An agent makes these changes in `maps-2/final/`.
2. An agent changes the code: stages and Bits & Bobs in the syllabus, the roadmap page (D-030), no tiers (D-026).
3. After both: an agent moves the bank: the maps into `problems/syllabus/`, tags of the problems, folders of the short questions, gates, and a database migration for what the learner has done.
4. A reviewer; the whole bank verified, walks through the site; then the owner is asked before a push. No PR of this branch before all of it is in.

**Next**: a review by a fresh agent, then the owner. Nothing in `problems/syllabus/` changes before the yes.

**After the yes, in one release** (verify refuses a CV problem without a tier and a skill the syllabus lacks, so the parts cannot go one by one)
- `problems/syllabus/`: the new maps in place of the old, stages in the format (`problems/SYLLABUS.md`), Bits & Bobs without them. CV topics have no goal and no gate today; blocks need a goal.
- Problems: `skills:` in all 101 and in the checkpoints of gates, `assumes:`, `after_ac:`; `tier:` out of the 60 CV problems; the `gate:` lines. The `svd` problems use quadratic forms too, which `linalg.md` does not say (`svd` names only `symmetric-eigen`).
- Shorts and concepts: the folders of `shorts/` and `ALSO` are skill ids; summaries and links (`concept:id`) use them too.
- Database: submissions store no skill, so progress and memory follow the problems. `short_answers` (`question`, `skills`) and `short_reports` (`question`, `skill`) store old names: a migration from the table, on production and `lunabitat_dev`.
- Code: `judge/catalog.py`, `judge/judge.py` (docstring); in the web `subjects.ts` (names, sidebar groups), `types.ts`, `server/roadmap.ts`, the roadmap page and its Memory view, the Tier column of the problem list, and the chart of learnt skills on the statistics page (`stats/Skills.svelte`, `lib/stats/stats.ts`: CV at the bottom, colours for four subjects).
- Documents: `CLAUDE.md`, `README.md`, `problems/SYLLABUS.md`, `problems/AUTHORING.md`, M-007, R-001.

**Traps**
- This branch, `claude/roadmaps`, also holds the old draft of D-024 (four subject files marked DRAFT, ten skills moved out of `cv.md`). Merged into `main` as it is, the draft would show on the site: replace it or take it out first.
- Every problem must fit the owner's card (16 GB): small models trained from nothing, larger ones only tuned in part.
