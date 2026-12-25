---
id: W-027
kind: work
title: New maps for three destinations, and the bank moved to them
summary: Fable and Opus each built all maps anew; the two sets are being merged. After a review and the owner's yes, today's bank, the roadmap page and the code that knows tiers move to them.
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

**Under way**: round 2, the merge (`data/drafts/maps-2/`), one agent (Opus 5.6, xhigh). `merged/from-today.json` is the table from the old skills to the new ones. Nothing on the ten maps builds on Bits & Bobs.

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
