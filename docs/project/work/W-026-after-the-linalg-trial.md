---
id: W-026
kind: work
title: What comes next, in order
summary: The one place for the order of the work, and for where the session stands (Now). The ideas for gradients-and-descent and random-variables wait for the owner's pick; so do their trials of the six problems in new ways of answering and of the ten of the first two blocks.
level: tech
status: active
links: [W-017, W-029, D-024, D-028, D-029, D-030, F-004]
updated: 2026-12-28
---
**Now** (2026-12-28, evening; written anew before every compaction, `PROJECT.md` says how)
- **Asked, not answered**: "Lấy bộ mười bài ★ và soạn trước bốn bài đầu?" The owner has the list `data/drafts/ideas-3/danh-sach-cho-ban.md` (no solutions; `ideas.md` beside it has them, do not tell). The ten: `the-smallest-push`, `which-way-is-down` (its idea is in `data/drafts/ideas-2/ideas.md`), `which-caption-fits`, `the-nudge-disagrees`, `gradients-gate`; `a-sheet-of-four`, `what-the-mask-leaves`, `how-loud-is-the-noise`, `how-many-are-enough`, `random-variables-gate`. Recommended first: `the-smallest-push`, `which-way-is-down`, `a-sheet-of-four`, `what-the-mask-leaves`; the owner tries them, then the other six. The rest of the old ideas may wait (`the-line-that-does-not-follow`, `safe-for-a-hundred-steps`, `a-fair-match`).
- **On their yes**: record the pick here; compose as the row "Compose a new problem" of `problems/briefs/README.md` says and as `data/drafts/formats-2/agents.txt` shows step by step (compose, review, fixes and Vietnamese, hints, hints review; Opus xhigh, Opus xhigh, Opus high, Sonnet high, Opus xhigh). At most 3 agents, one reviewer at a time. Tell the owner the added lines before each prompt goes out. The concept `expectation` is missing and is written first. `which-caption-fits` comes before `the-nudge-disagrees`, `how-loud-is-the-noise` before `how-many-are-enough`. Nothing has to be built.
- **No agent is running.** Branch `claude/next-two-blocks`, cut from `main` after PR 73, local, **not pushed**: docs, the owner's edit of `ideas.md`, the checks for Shorts in the reviewers' prompts, 25 short questions rewritten. `.claude/launch.json` stays uncommitted on purpose. Ask before pushing; before a PR: `verify-shorts`, `brief.py map`, the wayfold check, a scan for private data. The merge is the owner's.
- **The owner's to do**: try the six problems in new ways of answering and the 15 Shorts of GPT (on the site since PR 71; two of those need `sobel-magnitude` solved first), judge the ten problems of the first two blocks, then v3 can be released.
- **Said today**: a fault the owner finds in a short question becomes a check in `shorts-review.md` and `shorts-reread.md`, not a rule in `shorts/README.md`. The way of answering of an idea follows its goal, with no quota for code (their own edit). Skills show on a problem's page once it is solved; a gate says "Gate of".
- **Seen, not done**: `problems/hough-lines` says "ô (bin)" in Vietnamese where the rest says "khoảng (bin)"; the monospace font without "ố" (W-029).

The one place for the order. The owner chose it on 2026-12-26 (D-029, A) and moved the CV problems forward the same day. Tell the owner which brief is used before each batch; ask before pushing. At most 3 agents at once, one reviewer at a time.

1. and 2. **Done** (PR 66, 2026-12-26): the new maps, the bank moved to them, the roadmap page, no tiers, the migration of what was answered. Drafts and the table from the old skills to the new: `data/drafts/maps-2/final/` (git-ignored).
3. **Done** (PR 67, 2026-12-26): every CV problem is short, with a figure, concepts and Vietnamese (`warp-affine` has figures and Vietnamese from before, not shortened); five tests mended.
4. **Problems for the first new blocks** (which ones: D-024; every problem must fit the owner's card of 16 GB: small models from nothing, larger ones only tuned in part). Ideas for the two trial blocks are in, and the owner took **all twelve** (2026-12-26): `data/drafts/ideas-1/ideas.md` (git-ignored; its prompt `brief.md` beside it).
   - **Finished, all twelve** (2026-12-26), in both languages, with hints on the ten practice problems, PR 68: `contrast-is-a-slope` 800, `what-one-pixel-costs` 1000, `sure-and-wrong` 1100, `when-to-stop` 1200, `how-far-a-line-holds` 1400 (three answer steps and one of code; judge and web both take it), `derivatives-gate` 1300; `one-token-at-a-time` 800, `what-a-flag-is-worth` 1000, `which-machine-pays` 1200, `when-both-cameras-miss` 1200, `worlds-that-fit` 1400 (code), `events-gate` 1200. The first two are approved by the owner.
   - **Waits for the owner**: their judgement of the ten (on the site since 2026-12-26, PRs 68 and 69), the rating of `worlds-that-fit`. Then: the compose and gate prompts of this batch into `problems/briefs/`, once the ten are approved. State and every prompt: `data/drafts/compose-1/agents.txt`.
   - **To tell the owner with the ten**: steps split because a page taught two things: `contrast-is-a-slope` 3 to 4, `what-one-pixel-costs` 4 to 5, `sure-and-wrong` 4 to 5, `when-to-stop` 3 to 4, `which-machine-pays` 3 to 4; the reviewer of `worlds-that-fit` would rate it 1300 and not 1400 (the owner's pick stands).
   - The briefs for Shorts still speak of vision and linear algebra alone, as does "Tie it to vision" in `shorts/README.md`: to propose when their turn comes.
   - Open: a field that reads formulas (planned in D-018). Without it a typed difference quotient passes as a derivative at a point, so each such step also asks for something that needs the rule.
5. **New forms of problems** (D-031, D-032): built, and the first six problems in them are on the site (PR 71). What they taught and what is open: W-029.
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
