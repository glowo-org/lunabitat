---
id: W-016
kind: work
title: Linear-algebra blocks 4–5 (orthogonality, least squares)
summary: Phase 2 of D-019 goes on: practice problems and a gate for block orthogonality and block least-squares, through M-007 (Fable ideas, the owner picks, Fable composes, Opus reviews), with figures, the plainer voice and a Vietnamese translation (D-020, D-021).
level: tech
status: active
links: [D-019, F-010, F-011, M-007, D-020, D-021]
updated: 2026-12-24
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

**The last four are done** (2026-12-21): `orthogonality-gate`, `damped-and-weighted`, `response-curve-fit`, `least-squares-gate`, composed by Fable, reviewed, fixed and translated by Opus, on the branch **`claude/linalg-last-four`** (from `main`, pushed; its worktree folder in the scratchpad is gone since 2026-12-22, the five commits equal the untracked copies) with the two `gate:` lines of `problems/syllabus/linalg.md` and the counts in `PROJECT.md`. All four pass verify and a web walk; not tried on a phone, Firefox or Safari.

**PR 53 is closed, not merged** (2026-12-23): the owner closed it to have the four **shortened first**, then put on `main` (confirmed the same day). They predate D-022: not short, no concept linked, and an opening that has to follow the rules of W-023 (one goal for the whole problem; what it says one needs is a button). `response-curve-fit`, one page, is the trial with `shorten.md`; the other three have steps and take the brief of W-023. The branch `claude/linalg-last-four` (local and on GitHub) holds them: **keep it**, with the untracked copies of the four folders and the syllabus change in the main checkout, until a new PR with them is merged; then delete all of that and this item. The owner's word to start is there (2026-12-24): they are four of the 22 of W-023. **Waits for the owner**: the rating of `response-curve-fit`.
- `response-curve-fit`: `solve` returns R before the curve, because with the curve alone `np.polyfit` would pass and the skill would count as trained without being touched (the owner was told, 2026-12-21). Rated 1500, as the owner picked; the reviewer and the orchestrator would say 1400: asked 2026-12-21. The page has 2,686 words, the longest one-page problem.

A 5-hour usage limit cut two agents off on 2026-12-21; `SendMessage` to the same agent goes on from where it stopped.

Review findings go to `review-findings-<slug>.md` in the scratchpad, for the agent that fixes and translates.

**The briefs to use, word for word**: `problems/briefs/compose.md`, `compose-review.md` and `compose-prompts.md`. Ideas and a copy of the partial `damped-and-weighted`: `data/drafts/blocks-4-5/` on the dev machine (git-ignored; a reboot cleared the scratchpad once). The six landed problems are on main (PR #45).

**Open question to the owner** (asked 2026-12-18, no answer): should Opus check the Vietnamese of `coordinates-in-a-basis`, the one translation Fable made?

**New in `draw.py` since the six landed** (on `main` since PR #50): `rgb`, `grey`, `Plane.swatch`, `bars` with `bar_scale`, `Camera` with `Space.camera`, groups and `score=` in `Space.best_view`; a superscript keeps clear of a leaning letter, so `P^{-1}` needs no workaround; `Widget(..., lang)` brings the Vietnamese words, and verify fails a Vietnamese page without them. Tell the composers, and the one who resumes `damped-and-weighted`: its `figures.py` is older than these. `data/drafts/tools/figures-dump.py` writes every figure of every variant, to compare before and after a change in `draw.py`.

**Traps**: every gate checkpoint names its one skill (`skills: [id]`), or verify fails. Figures must never draw an asked value. Fixed examples must be no variant's values.
