---
id: W-026
kind: work
title: What comes next, in order
summary: The CV problems are all short (PR 67); of the twelve ideas the owner took for the first two new blocks, all are finished (PR 68) and wait for the owner's judgement (D-029).
level: tech
status: active
links: [W-017, W-029, D-024, D-028, D-029, D-030, F-004]
updated: 2026-12-28
---
The one place for the order. The owner chose it on 2026-12-26 (D-029, A) and moved the CV problems forward the same day. Tell the owner which brief is used before each batch; ask before pushing. At most 3 agents at once, one reviewer at a time.

1. and 2. **Done** (PR 66, 2026-12-26): the new maps, the bank moved to them, the roadmap page, no tiers, the migration of what was answered. Drafts and the table from the old skills to the new: `data/drafts/maps-2/final/` (git-ignored).
3. **Done** (PR 67, 2026-12-26): every CV problem is short, with a figure, concepts and Vietnamese (`warp-affine` has figures and Vietnamese from before, not shortened); five tests mended.
4. **Problems for the first new blocks** (which ones: D-024; every problem must fit the owner's card of 16 GB: small models from nothing, larger ones only tuned in part). Ideas for the two trial blocks are in, and the owner took **all twelve** (2026-12-26): `data/drafts/ideas-1/ideas.md` (git-ignored; its prompt `brief.md` beside it).
   - **Finished, all twelve** (2026-12-26), in both languages, with hints on the ten practice problems, PR 68: `contrast-is-a-slope` 800, `what-one-pixel-costs` 1000, `sure-and-wrong` 1100, `when-to-stop` 1200, `how-far-a-line-holds` 1400 (three answer steps and one of code; judge and web both take it), `derivatives-gate` 1300; `one-token-at-a-time` 800, `what-a-flag-is-worth` 1000, `which-machine-pays` 1200, `when-both-cameras-miss` 1200, `worlds-that-fit` 1400 (code), `events-gate` 1200. The first two are approved by the owner.
   - **Waits for the owner**: their judgement of the ten (on the site since 2026-12-26, PRs 68 and 69), the rating of `worlds-that-fit`. Then: the compose and gate prompts of this batch into `problems/briefs/`, once the ten are approved. State and every prompt: `data/drafts/compose-1/agents.txt`.
   - **To tell the owner with the ten**: steps split because a page taught two things: `contrast-is-a-slope` 3 to 4, `what-one-pixel-costs` 4 to 5, `sure-and-wrong` 4 to 5, `when-to-stop` 3 to 4, `which-machine-pays` 3 to 4; the reviewer of `worlds-that-fit` would rate it 1300 and not 1400 (the owner's pick stands).
   - The briefs for Shorts still speak of vision and linear algebra alone, as does "Tie it to vision" in `shorts/README.md`: to propose when their turn comes.
   - Open: a field that reads formulas (planned in D-018). Without it a typed difference quotient passes as a derivative at a point, so each such step also asks for something that needs the rule.
5. **New forms of problems** (the owner, 2026-12-26: a session of its own, beside this one; the same evening: decided, D-031 and D-032, plan and pilots in W-029). It touches `judge/` and `web/`, so it works in a git worktree of its own, on a branch cut from `claude/first-new-blocks` (which changes `judge/draw.py`, `judge/templates.py`, `judge/judge.py`), never in this folder. The dev database `lunabitat_dev` holds one queue of submissions: a second dev web would judge this session's submissions with its own files, and the other way round, so it needs a port and a database of its own, or `LUNABITAT_WORKER=off` and no submissions.
6. **The documents** (the owner, 2026-12-26: before the ideas of W-029) are cleaned, and the nine lines of D-033 stand in the briefs (2026-12-27). The first six problems in the new ways of answering are composed and wait for the owner to try them (W-029). The ideas for `gradients-and-descent` and `random-variables`: the owner said yes on 2026-12-28; `problems/briefs/ideas.md`, changed only where it speaks of the blocks. Four of the ideas that wait in W-029 stand in these blocks (`which-way-is-down`, `the-line-that-does-not-follow`, `safe-for-a-hundred-steps`; `a-fair-match`), so the new ones fill the gaps around them and `better-twice-worse-together`. The list is in (2026-12-28, one round of remarks): seven practice problems and two gates, `data/drafts/ideas-3/ideas.md`, and for the owner, without solutions, `danh-sach-cho-ban.md` there. The smallest set to train every skill is ten problems, `which-way-is-down` among them; recommended: that set, the first two of each block first. **Waits for the owner's pick**; nothing is composed before that. State: `data/drafts/ideas-3/agents.txt`.
7. **More Shorts** (W-017) for what the owner learns next, while the others wait.

Not placed: problems on the owner's own photos (F-004, deferred by D-028), and the Today page, the part of D-019 not built (D-017; a sketch in R-001).

**Waits for the owner** besides the proposals (the lines for the prompts: D-033) (asked 2026-12-25, nothing hangs on it)
- Practice for `column-space-and-rank`: the fifth step of `linear-systems-gate` asks for a basis of the column space, and no practice problem trains it (the review of 2026-12-26). Recommended: a passage in checkpoint 3 or 4 of `count-the-solutions`, and short questions for the skill, which has none. To propose with the next problems.
- Still wanted in `judge/draw.py`: a table with heads in words, a logarithmic axis and an x axis at y = 0 in `Graph`, dots and arrows, a ramp of greys, cells of gray with and without numbers, a stacked bar, brackets in captions, stacked sub- and superscripts, a check for words cut off at the edge; and `proof-sheet.mjs`, which at times shoots before the fonts are there. Lists: `data/drafts/cv-short/findings.md`, `data/drafts/briefs-pr42/draw-wishes.md`, `data/drafts/blocks-6-8/agents.txt`.
- Branches that can go on their word: every merged `claude/*` and `gpt/*` on GitHub and here (`claude/linalg-last-four` too: its four problems are on `main` in their short form).

`/home/glowo/Programming/lunabitat-nhap/` holds a first attempt the owner set aside: take nothing from it, and do not name it to agents.

**Remarks on the gates** come when the owner takes one: then all eight change alike.

**Tools**: `problems/briefs/README.md`. What each batch sent and got back: `data/drafts/<batch>/` with its `agents.txt` (git-ignored).
