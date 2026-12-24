---
id: W-023
kind: work
title: The linear-algebra problems finished (D-022, F-014, F-015)
summary: 3 of the 25 linear-algebra problems are finished and approved by the owner; 22 are left (18 on main, 4 on their own branch) and go through the same passes in batches, before anything new goes online.
level: tech
status: active
links: [D-022, F-010, F-014, F-015, W-016, W-021, W-026]
updated: 2026-12-24
---
Job 1 of W-026. **The owner approved** `split-along-a-line`, `rows-and-transposes` and `rotate-about-centre` as they are on the site (2026-12-24): they are the model. Branch for the rest: `claude/linalg-rest` (local, from `claude/shorts-hints`, PR 61).

**The passes, in the order the owner asked for them**, and where the 25 stand:

| Pass | Done | Left |
|---|---|---|
| 1. Figures, a plainer voice, Vietnamese (D-020, D-021) | 25 | 0 |
| 2. Short: each page its own lesson, about half as long (D-022) | 3 | 22 |
| 3. Concepts as buttons; what the opening says one needs to know is linked right there | 3 | 22 |
| 4. The opening says the goal of the whole problem, one idea, no list of steps | 3 | 22 |
| 5. Other problems named by title are links with the learner's progress | 25 (automatic) | 0 |
| 6. Hints: one idea in a few words, right after the question; not in a gate | 3 | 17 |

**The 22**, in the order of the roadmap (words now):
- vectors: `mix-two-colours` 2471, `descriptor-angles` 2045, `cross-product-lines` 4185, gate `vectors-gate` 1984
- linear maps: `columns-of-a-matrix` 4074, `build-a-transform` 4537, gate `linear-maps-gate` 2327
- linear systems: `eliminate-by-hand` 4119, `area-scale-and-inverse` 6351, `count-the-solutions` 6588, `lu-partial-pivoting` 1454 (one page), gate `linear-systems-gate` 3212
- orthogonality: `coordinates-in-a-basis` 4628, `one-map-two-bases` 5271, `where-the-camera-stands` 6394, `straighten-a-frame` 4288, gate `orthogonality-gate` 3982 (*)
- least squares: `best-fit-by-hand` 5053, `what-a-fit-can-reach` 5916, `damped-and-weighted` 6454 (*), `response-curve-fit` 2354 (one page, *), gate `least-squares-gate` 3138 (*)

(*) not on `main`: W-016. The owner has solved `mix-two-colours`, `columns-of-a-matrix`, `build-a-transform`; next on their way are `descriptor-angles`, `cross-product-lines`, the gates of the first two blocks, then linear systems [so start with those].

**How** (`problems/briefs/`, the row "Shorten a problem with steps" of its README): batches of three; one agent per problem shortens (Opus, high), a fresh one reviews the batch (Opus, xhigh), the writers apply it and translate, a Sonnet agent (high) solves and writes the hints, an Opus agent (xhigh) reviews them. The two one-page problems take `shorten.md`. Before phase 1: grep each title in the bank and send the writer the facts other problems quote.

**Up to 8 agents at once for these 22 problems** (the owner, 2026-12-24; elsewhere it stays 3). Reviewers still one at a time.

**Where it stands (2026-12-24, night)**: all 22 are written short in English. `data/drafts/linalg-batch-1/agents.txt` has who wrote what, what is reviewed, and the order of what comes next; the prompts are in `data/drafts/linalg-batch-<n>/`. One reviewer at a time (the owner did not lift the rule when asked).
- **Finished and committed**: batch 1 (`descriptor-angles`, `cross-product-lines`, `vectors-gate`) and batch 2 (`eliminate-by-hand`, `area-scale-and-inverse`, `count-the-solutions`).
- Batch 3 (`mix-two-colours`, `columns-of-a-matrix`, `build-a-transform`): reviewed, translated, committed; its hints wait for their review.
- Batch 4 (`coordinates-in-a-basis`, `one-map-two-bases`, `where-the-camera-stands`, and four concepts): being reviewed.
- Wait for the reviewer: batch 5 (`straighten-a-frame`, `best-fit-by-hand`, `what-a-fit-can-reach`), batch 7 (the other four gates; the owner, 2026-12-24: they need not wait for a word on `vectors-gate`, remarks come when they take a gate), batch 6 (`damped-and-weighted`, `lu-partial-pivoting`, `response-curve-fit`).
- After a review: the writers apply it and translate (phase 2), then a Sonnet agent writes the hints (not for gates), then their review. At the end: `verify` of the whole bank, a look at the web, then ask the owner for the PR.
- Found on the way: 3D figures seen from behind show a left-hand rule (`area-scale-and-inverse`, on production too). Every reviewer checks for it now.

**Concepts the bank lacked** are written beside (row "Shorten a problem that is already on prod" of the briefs' README: one agent for the concepts, links added in phase 2): `unit-circle`, `cross-product`, `elimination`, `matrix-inverse`; and `basis`, `rank-nullspace`, `orthogonal-matrix`, `gram-schmidt`, which later overviews name as needed (the first four are reviewed with batch 2, the others with batch 4). They serve "See why" of future Shorts too, so those skills need no `_summary.py`.

**A gate has no hints, and no concept links on its overview and briefs** (the owner, 2026-12-24): it checks whether a block is solid, and a concept says how to do what it checks. Its pages after may link. So pass 6 is for 17 of the 22, and pass 3 of a gate is about its pages after.

**Traps**
- `show(p)` values that only cut text used break the old `*.vi.md` until phase 2.
- The owner has not solved most of these: do not tell in chat what checkpoints or hints say.
- `response-curve-fit`: `solve` returns R before the curve on purpose (W-016).
- Dev server only with `preview_start web-dev-lan`; it stops between sessions.

**Tools**: `problems/briefs/tools/` (`count-steps.py`, `cdp.mjs`); on the dev machine `data/drafts/tools/` (`press-links.mjs`, `verify-parts.sh`: the whole bank in five parallel parts, about 3 minutes).
