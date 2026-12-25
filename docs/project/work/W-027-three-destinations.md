---
id: W-027
kind: work
title: Three destinations instead of one, and no tiers
summary: Three destinations, seven foundations and Bits & Bobs, in stages, blocks and skills, and no tiers; Fable and Opus built all maps anew, and the two sets are being merged.
level: tech
status: active
links: [D-001, D-016, D-019, D-024, F-010, W-026]
updated: 2026-12-25
---
**The owner, 2026-12-25**: CV was the one destination, and that runs through all the docs. Two more now, side by side or helping each other: **reinforcement learning for large models** and **generative modeling**. The **tiers of CV go**: they are only problems with other aims and lessons, or another format to submit. The roadmap grows and changes with it. The draft (D-024) is **not approved**; it is to be talked over. First question: are subjects needed beyond signals, calculus, probability and ML?

**The owner, the same day**: "large models" means image generators too, not language models alone. So the two new destinations meet: tuning an image generator by rewards.

**The owner, later that day** (what was proposed below is agreed, but for the tools)
- Two more foundations: *deep learning* and *language models*. So ten subjects: three destinations (CV, RL for large models, generative modeling) and seven foundations (linear algebra, calculus, probability, signals, ML, deep learning, language models).
- **No subject for tools**: NumPy and PyTorch are learnt on the way in the other subjects; questions on how the tools work may join the Shorts later.
- The destinations lead into **research**: from the foundations to the core of what research works on.
- Every subject is cut into large **stages** (chặng), under them blocks, under those skills. From basic to advanced; after that stages that go deeper, turn into one niche of research, or cross several subjects.
- **Two agents, Fable 5.2 and Opus 5.6, effort xhigh, each build the full map of every subject, CV and linear algebra too, from nothing: they do not read the maps there are.** Perhaps a second round with the same two, if the brief has to change. Then the final maps are put together and everything is brought up to date.

**Round 1 is back** (2026-12-26): Opus 54 stages, 131 blocks, 519 skills (333 in core stages, 24 branch stages); Fable 45, 134, 543 (409 core, 14 branches). No errors in either. Everything in `data/drafts/maps-1/` (git-ignored): the brief, the checker, both sets, `path.md` and `notes.md` of each, `hai-ban-do.html` (side by side, sent to the owner).
- *They agree*: foundations in thin slices just before use; the way winds between subjects and reaches RL first; research craft as a stage of its own; branches only once chosen; tools, trees and support vector machines left out.
- *Opus is better in*: branches on every subject (Fable leaves linear algebra and ML without), rewards for image generators in the core (the owner counts them among large models; Fable makes them a branch behind stochastic calculus), vision-language models in the core, video and world models, what research works on this year.
- *Fable is better in*: the core of the foundations, cut finer and with everything one practises (transposes, orthogonal matrices, integrals), standard names one can look up, pretrained representations before detection, inverse problems.
- *Neither has*: the classical image analysis of today's bank (thresholds, morphology, connected components, integral image, Hough, shape): 11 problems train nothing else; with the NumPy skills, 28 skills of today have no place, among them 12 with 90 short questions. Nor what a master's course may take for granted though no destination uses it (trees, support vector machines, recurrent networks, learning theory in Fable's).

**The owner's choice** (2026-12-26): no second round; the two sets are merged (stages and branches after Opus, core skills and names after Fable), one agent merges, another reviews. **Classical image analysis stays, and what master's courses take for granted comes in, but not as optional stages: an eleventh subject in the manner of *Bits & Bobs* gathers such skills, without stages, related ones in groups. Skills that have no place on the main maps and are too good to drop may go there too. Video and world models are left out.**

**Under way**: round 2, the merge (`data/drafts/maps-2/`). **The new maps keep their own names** (the owner, 2026-12-26): nothing of today has to keep its id or its block; a table from the old skills to the new ones carries over the problems, the short questions, the progress, the memory and the gates (`merged/from-today.json`). Nothing on the ten maps builds on Bits & Bobs. Then a review, then the owner. After the owner's yes: `problems/syllabus/`, the roadmap page (stages), and the points under "What it touches". Nothing in `problems/syllabus/` changes before.

**Proposed in chat**: two new subjects, *deep learning* (cut out of ML: networks, training, attention, fine-tuning, running large models) and *language models* (tokens, autoregression, decoding, pretraining, instruction tuning); one small one, *tools* (NumPy, PyTorch), cut out of CV. No subject of their own, but blocks: sampling and Monte Carlo, Markov chains and random walks, latent variables (probability); differential equations, constraints (calculus). The basics of RL belong to the RL destination. Left out: control theory, game theory, measure theory, graphs.

**Outline of the destinations, made in chat**
- *RL for large models*: (1) states, actions, rewards, values; (2) policy gradients, baselines, actor and critic; (3) small safe steps: ratios, clipping, KL (PPO); (4) where rewards come from: preferences, checkable answers, reward hacking; (5) language models: PPO, GRPO, and DPO without RL; (6) image generators: denoising as a chain of decisions, preferences on images. Block 6 needs diffusion from the other destination.
- *Generative modeling*: (1) likelihood and autoregression; (2) latent variables: VAE; (3) flows and GANs; (4) diffusion: adding and taking away noise, the score; (5) sampling: differential equations, flow matching, fewer steps; (6) steering: conditions, guidance, text to image; (7) measuring what was generated.
- Every problem must fit the owner's card (16 GB): small models trained from nothing, larger ones only tuned in part.

**What it touches** (`--impact D-001 D-016`; carried out only after the owner's go-ahead)
- STORY.md: the axis names CV alone and calls the other subjects its foundation: a draft for the owner to confirm.
- D-016 (CV is the destination) and D-001 (four tiers) get decisions that supersede them; D-019 (order) and D-024 (draft roadmap) are written anew; D-024 left out reinforcement learning and differential equations, which was right for CV alone.
- PROJECT.md; the names and scopes of v2 ("tiers 3–4") and v3; F-004, F-009, F-010, D-010, D-011, D-015, M-001 speak of tiers.
- Code: `tier:` in 60 problems and in the topics of `cv.md`, checks in `judge/catalog.py`, `judge/judge.py`, and in the web the roadmap, `subjects.ts`, `types.ts`, `memory/shorts.ts`. CV topics have no goal and no gate, as the blocks of the other subjects have.
