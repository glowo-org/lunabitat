---
id: R-001
kind: reference
title: v3 technical sketch (skill graph, variants, memory, answer kinds)
summary: How v3 was sketched on 2026-12-10 (D-017, D-018, F-010, F-011), with what is built since and what is not.
level: tech
links: [D-017, D-018, D-027, F-010, F-011, W-027]
updated: 2026-12-26
---
Written while proposing v3; the owner then picked the recommended option everywhere. Built parts point to where they are described now; the rest is still a sketch.

## Skill graph and roadmaps (F-010)

- Built: one syllabus file per subject, prerequisites across subjects, blocks with a goal, reading and a gate. Format: `problems/SYLLABUS.md`; parser and checks: `judge/catalog.py`; page: `web/src/lib/server/roadmap.ts`.
- To change under W-027: a level of stages above the blocks (D-027), a subject without stages (Bits & Bobs), and no tiers on CV topics and problems (D-026).

## Variants (F-011)

- Built: `variants.py`, a pool of 30 by default, every variant verified, `variants.lock`, the attempt stores its variant. Format: the docstring of `judge/judge.py`; how to write one: `problems/AUTHORING.md`.
- Not built: fewer checkpoints on later attempts (`stage`: scaffolded first, merged later).

## Memory (D-017, F-005)

- Built: the rules are in [[M-009]], the code in `web/src/lib/memory/` and `web/src/lib/server/memory.ts`. State is a replay of graded submissions, so changing a rule or weight needs no migration. Refit the weights once there are a few hundred reviews.
- Not built: a Today page that picks the review problems covering the most due skills, caps reviews per day and adds the next problem of the active block. Shorts and the Memory view of the roadmap do part of it.

## Answer kinds and interaction (D-018)

- Built: numbers, vectors and matrices (`judge/answers.py`), and the widgets in `web/src/lib/widgets/`.
- Not built, each to come when a problem needs it (D-011): `choice`, for concept checks; `expression`, parsed with a restricted grammar in the judge (`sympy` in the judge's own dependency group, never a solution environment), equal when `simplify(a - b) == 0` or, failing that, at random points of a declared domain; a sampler with a budget (each draw a server call counted per attempt); a signal viewer and an image viewer.
- Not built: chained pages. A checkpoint with `uses: previous` is rendered at attempt time from the learner's previous answers, the checker gets the same inputs, and `verify` runs it on the reference's answers and on perturbed ones.
