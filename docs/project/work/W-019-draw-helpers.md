---
id: W-019
kind: work
title: Shared drawing helpers and two widget fixes
summary: Before Fable composes again (2026-12-21 06:00), move the helpers the composers wrote for themselves into draw.py, and finish the Vectors and LinearMap widgets (scrolling with a finger, words in the page's language).
level: tech
status: active
links: [W-016, W-017, D-020, D-021]
updated: 2026-12-19
---
**Goal**: the next problems of W-016 find these helpers in `judge/draw.py` instead of writing them again, and Vietnamese pages have no English words in their widgets. Branch `claude/draw-helpers`. The owner said go (2026-12-19).

**Plan** (one agent per job, Opus 5.5 high; then one reviewer; then a fresh agent applies the review):
1. Agent "helpers": into `judge/draw.py`
   - a colour for the screen, a swatch, and a panel of three bars (`columns-of-a-matrix` `_rgb`/`_pixel`, `mix-two-colours` `_rgb`/`_panel`, `one-map-two-bases` `_rgb`/`_swatch`/`_bars`);
   - a camera pyramid in `Space` (`one-map-two-bases` `_camera`, `where-the-camera-stands` `_pyramid`);
   - a view for arrows from several start points (`where-the-camera-stands` `_view`, `straighten-a-frame` `_view`);
   - a superscript after an italic capital must not overlap it (`P^{-1}`).

   Then the problems use them.
2. Agent "widgets": `Vectors.svelte` gets the `hold` fix of LinearMap; every word of both widgets can be given in the page's language, and the nine problem widgets pass Vietnamese ones.
3. Review, fixes, `verify`, `pnpm check`/`test`, a look at the pages, then a PR (ask before pushing).

**Check**: `data/drafts/tools/figures-dump.py` writes every figure of every variant in both languages; `data/drafts/draw-helpers/before/` is how they were before this work (17086 figures). `diff -rq` must show only the changes meant.

**Done** (2026-12-19): the baseline; step 1 (`rgb`, `grey`, `Plane.swatch`, `bars`, `bar_scale`, `Camera`, `Space.camera`, groups and `score=` in `Space.best_view`, superscripts clear of leaning letters); step 2. The figures that differ from the baseline are the ones meant: panels and cameras of `mix-two-colours` and `one-map-two-bases`, `two_patches` in `best-fit-by-hand`, superscripts in three problems, and the Vietnamese words of the widgets.

**Next**: the review, then a fresh agent applies it.

**Trap**: `problems/damped-and-weighted/` is W-016's unfinished problem, untracked: leave it alone, and tell its next composer about the new helpers.
