---
id: W-016
kind: work
title: Linear-algebra blocks 4–5 (orthogonality, least squares)
summary: Phase 2 of D-019 goes on: practice problems and a gate for block orthogonality and block least-squares, through M-007 (Fable ideas, the owner picks, Fable composes, Opus reviews), with figures, the plainer voice and a Vietnamese translation (D-020, D-021).
level: tech
status: active
links: [D-019, F-010, F-011, M-007, D-020, D-021]
updated: 2026-12-21
---
**Goal**: the roadmap shows blocks 4 (orthogonality: basis, change-of-basis, orthogonal-matrix, gram-schmidt) and 5 (least-squares: least-squares, projection-matrix, qr-least-squares, regularized-least-squares) empty. The owner asked to compose them (2026-12-18).

**Plan**:
1. A Fable 5.2 ideas agent (high) proposes practice problems for each skill and one gate per block (AUTHORING §1). The orchestrator vets them and reports to the owner, who picks.
2. Branch `claude/linalg-blocks-4-5`. For each picked problem: a Fable 5.2 composer (high) writes it with figures and the voice of AUTHORING §2, then an Opus 5.5 reviewer (high, one at a time) checks it, and a fresh Opus 5.5 agent (high) applies the findings and adds the Vietnamese translation (the owner, 2026-12-18; `coordinates-in-a-basis` had its fixes and translation from the Fable composer, before this was said). At most 3 agents at once.
3. Verify, walk each through the dev web (`e2e-attempt-refs.mjs`), the gate's checkpoints name their skills, then a PR.

**Picked** (owner, 2026-12-18, 10 of the 12 ideas in `ideas-blocks-4-5.md`):
- orthogonality: `coordinates-in-a-basis` 1000, `one-map-two-bases` 1200, `where-the-camera-stands` 1200, `straighten-a-frame` 1300, gate `orthogonality-gate` 1300;
- least-squares: `best-fit-by-hand` 1100, `what-a-fit-can-reach` 1300, `damped-and-weighted` 1400, `response-curve-fit` 1500 (code), gate `least-squares-gate` 1400.
Left out: `rotations-from-6d`, `more-matches-than-unknowns`.

**Done** (composed, reviewed, fixed, translated, committed): `coordinates-in-a-basis`, `best-fit-by-hand`, `one-map-two-bases`, `where-the-camera-stands`, `straighten-a-frame`, `what-a-fit-can-reach`.

**The last four** (the owner said go, 2026-12-21; at most 3 agents at once). Agents work in the checkout of `claude/cv-figures`, where the folders stay untracked. A finished problem is copied to the branch **`claude/linalg-last-four`** (from `main`, a worktree in the scratchpad, not pushed) and committed there, with its `gate:` line of `problems/syllabus/linalg.md`.
- `orthogonality-gate`, `damped-and-weighted`: **done**, committed on that branch.
- `response-curve-fit` (code): composed and reviewed (nothing blocking); fixed and translated; the page is being cut from 2,877 words to about 2,300 by the same agent (the longest one-page problem in the bank has 1,840). `solve` returns R before the curve, because with the curve alone `np.polyfit` would pass and the skill would count as trained without being touched (the owner was told, 2026-12-21). The reviewer would rate it 1400, the owner picked 1500: asked 2026-12-21.
- `least-squares-gate`: a Fable composer is on it. It may name the two problems above: check its references when they are done.
- When all four are in: the counts in `PROJECT.md` (81 problems, 21 of linear algebra), then ask the owner before pushing.

A 5-hour usage limit cut two agents off on 2026-12-21; `SendMessage` to the same agent goes on from where it stopped.

Review findings go to `review-findings-<slug>.md` in the scratchpad, for the agent that fixes and translates.

**The briefs to use, word for word**: `problems/briefs/compose.md`, `compose-review.md` and `compose-prompts.md`. Ideas and a copy of the partial `damped-and-weighted`: `data/drafts/blocks-4-5/` on the dev machine (git-ignored; a reboot cleared the scratchpad once). The six landed problems are on main (PR #45).

**Open question to the owner** (asked 2026-12-18, no answer): should Opus check the Vietnamese of `coordinates-in-a-basis`, the one translation Fable made?

**New in `draw.py` since the six landed** (on `main` since PR #50): `rgb`, `grey`, `Plane.swatch`, `bars` with `bar_scale`, `Camera` with `Space.camera`, groups and `score=` in `Space.best_view`; a superscript keeps clear of a leaning letter, so `P^{-1}` needs no workaround; `Widget(..., lang)` brings the Vietnamese words, and verify fails a Vietnamese page without them. Tell the composers, and the one who resumes `damped-and-weighted`: its `figures.py` is older than these. `data/drafts/tools/figures-dump.py` writes every figure of every variant, to compare before and after a change in `draw.py`.

**Traps**: every gate checkpoint names its one skill (`skills: [id]`), or verify fails. Figures must never draw an asked value. Fixed examples must be no variant's values.
