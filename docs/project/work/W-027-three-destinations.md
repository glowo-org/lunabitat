---
id: W-027
kind: work
title: Three destinations instead of one, and no tiers
summary: The owner adds reinforcement learning for large models and generative modeling as destinations beside CV and drops the tiers; Fable and Opus each build all ten maps anew, in stages, blocks and skills, and the final maps are put together from both.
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

**Under way**: round 1. Brief, checker and results: `data/drafts/maps-1/` (git-ignored). Nothing in `problems/syllabus/` changes before the final maps are approved. To settle when they are put together: where the skills of today go (ids that problems, shorts and concepts use, those of the topic `numpy` among them), how the roadmap page shows stages, and the points under "What it touches".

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
