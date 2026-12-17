---
id: W-013
kind: work
title: Figures, interactive explainers and a friendlier voice in problem pages
summary: The owner found the linear-algebra pages text-only and dry (2026-12-14). Add per-variant figures and a small set of interactive widgets to statements, write a voice guide for composers, pilot it on one problem, then revise the bank.
level: tech
status: active
links: [D-020, D-018, F-011, M-007]
updated: 2026-12-17
---
**Goal**: pages a learner can see, not only read (D-020, proposed). Branch `claude/visual-statements`, on top of `claude/v3-phase1-rest`.

**Plan**:
1. Judge: `judge/draw.py`, a small SVG library (plane, grid, arrows, points, polygons, angles, a transformed grid). A problem's `figures.py` has one function per figure, taking the variant's parameters. Pages write `![caption](figure:name)`; the judge puts the SVG in its place in `page` and in the problem list. verify renders every figure on every variant.
2. A figure function may return a widget instead: a config for an interactive Svelte component, with an SVG as its fallback. Web: mount widgets found in page HTML. First widgets: `linear-map` (drag where the basis lands; the grid, a shape and the matrix follow) and `vectors` (sum, projection, angle).
3. Voice and figure rules in `problems/AUTHORING.md` and the composer brief.
4. Pilot: `columns-of-a-matrix` revised by Fable 5.2 with figures, a widget and the new voice; reviewed by Opus 5.5; shown to the owner.
5. If the owner likes it: the other 14 linear-algebra problems, then CV problems as they are touched.

**Done**: steps 1–3. `judge/draw.py`; `figures.py` drawn by `page`, `list` and verify; the web renders `![caption](figure:name)` (`web/src/lib/server/markdown.ts`) and mounts widgets (`web/src/lib/widgets/`: `linear-map`, `vectors`). Proof sheets on the dev server, `/dev/pages/<slug>?v=N` (no sign-in, dev only), and `web/scripts/proof-sheet.mjs` screenshots them with headless Chrome so agents can look at their figures. Voice and figure rules in `problems/AUTHORING.md` §2–3.

Pilot (2026-12-14): Fable 5.2 rewrote `columns-of-a-matrix` with 13 figures and a widget; the generic helpers it wrote moved into `draw.py` (output unchanged on all 30 variants); primes, word captions, widget `names`/`readout` and page-sized screenshots fixed. Opus review: figures true to the numbers, no leak; fixes applied by the composer (widget settings, thin variants, wire colours, a figure for "what a drawing loses", a plainer voice, two more figures). The review's lessons are in AUTHORING §2. `show(p)` in figures.py gives the templates numbers the variant does not hold, so pages need no arithmetic in Jinja. The pilot walks through the dev web.

Two more for quick feedback (owner, 2026-12-15, revised by Opus 5.5 instead of Fable): `build-a-transform` (22 figures, two widgets, every frame drawn as the page states it) and the CV problem `warp-affine` (4 figures: the roles of M, forward against inverse mapping, bilinear weights as areas, the out-of-range rule). `draw.py`: numbers along the lower edge of a screen, `turn_arrow`, more Greek letters and symbols (`^\circ`); a KaTeX root in a figure caption keeps its sign.

Those two were merged (PR #35) before their review. Review afterwards (Opus 5.5): `build-a-transform`'s checkpoint 4 brief drew v0's shear factor (k = 1/2); figures true on all 30 variants otherwise; layout, wording and `warp-affine` fixes. The composers apply them on `claude/review-visual`; lessons in AUTHORING §2; `draw.py` gained `turn_arrow(head=False)` and `arc_segments`.

Rollout (owner, 2026-12-17: D-020 A, all of them) on `claude/linalg-style`. For each of the 13 other linear-algebra problems: an Opus reviser (figures, voice), an Opus reviewer (one at a time), then the reviser applies the findings and adds the Vietnamese translation (D-021). At most 3 agents at once; for this rollout the owner allowed 7 (2026-12-17), reviewers still one at a time. Order by block:
- vectors: `mix-two-colours`, `descriptor-angles`, `split-along-a-line`, `cross-product-lines`, `vectors-gate`;
- linear-maps: `rows-and-transposes`, `rotate-about-centre`, `linear-maps-gate`;
- linear-systems: `eliminate-by-hand`, `area-scale-and-inverse`, `count-the-solutions`, `lu-partial-pivoting` (code), `linear-systems-gate`.

**Done in the rollout**: `mix-two-colours`, `split-along-a-line`, `descriptor-angles`, `cross-product-lines`, `vectors-gate` (block `vectors` complete), `rows-and-transposes`, `area-scale-and-inverse`, `linear-maps-gate`, `rotate-about-centre` — batch 1, PR #41, merged and deployed 2026-12-17 (owner asked: ship what is done, the rest in a later batch). Batch 2: `lu-partial-pivoting`, `eliminate-by-hand`, `count-the-solutions`.

**Traps**: a figure must never draw what a field asks for (the answer). SVG goes on one line in the markdown, or a blank line inside it ends marked's HTML block.
