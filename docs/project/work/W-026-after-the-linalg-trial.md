---
id: W-026
kind: work
title: What comes next, in order
summary: The CV problems are all short (PR 67); of the twelve ideas the owner took for the first two new blocks, two are being composed as a trial (D-029).
level: tech
status: active
links: [W-017, D-024, D-028, D-029, D-030, F-004]
updated: 2026-12-26
---
The one place for the order. The owner chose it on 2026-12-26 (D-029, A) and moved the CV problems forward the same day. Tell the owner which brief is used before each batch; ask before pushing. At most 3 agents at once, one reviewer at a time.

1. and 2. **Done** (PR 66, 2026-12-26): the new maps, the bank moved to them, the roadmap page, no tiers, the migration of what was answered. Drafts and the table from the old skills to the new: `data/drafts/maps-2/final/` (git-ignored).
3. **Done** (PR 67, 2026-12-26): every CV problem is short, with a figure, concepts and Vietnamese (`warp-affine` has figures and Vietnamese from before, not shortened); five tests mended.
4. **Problems for the first new blocks** (which ones: D-024; every problem must fit the owner's card of 16 GB: small models from nothing, larger ones only tuned in part). Ideas for the two trial blocks are in, and the owner took **all twelve** (2026-12-26), a few composed first for the owner to judge: `data/drafts/ideas-1/ideas.md` (git-ignored; its prompt `brief.md` beside it).
   - `derivatives`: contrast-is-a-slope 800, what-one-pixel-costs 1000, sure-and-wrong 1100, when-to-stop 1200, how-far-a-line-holds 1400 (three answer steps and one of code: tried on a toy, the judge takes it; the web not tried), derivatives-gate 1300.
   - `events-and-conditioning`: one-token-at-a-time 800, what-a-flag-is-worth 1000, which-machine-pays 1200, when-both-cameras-miss 1200, worlds-that-fit 1400 (code, written last), events-gate 1200.
   - **Trial of composing, under way** (branch `claude/first-new-blocks`; the owner, 2026-12-26): `contrast-is-a-slope` and `one-token-at-a-time`, with the wording the owner approved that day: `data/drafts/compose-1/compose.md`, `changes.diff` against `problems/briefs/compose.md`. What changed: the three destinations in place of vision, who the learner is, four lessons of the last batches; the rule on openings in `problems/AUTHORING.md` with it. When the owner has approved the two problems, the new wording goes into `problems/briefs/` and the other ten follow. State: `data/drafts/compose-1/agents.txt`.
   - The concepts the later problems need: the rules of differentiation, e^x and ln, the sigmoid, conditional probability, Bayes' rule. `ideas.md` and the briefs for Shorts still speak of vision and linear algebra alone, as does "Tie it to vision" in `shorts/README.md`: to propose when their turn comes.
   - Open: a field that reads formulas (planned in D-018). Without it a typed difference quotient passes as a derivative at a point, so each such step also asks for something that needs the rule.
5. **More Shorts** (W-017) for what the owner learns next, while the others wait.

Not placed: problems on the owner's own photos (F-004, deferred by D-028), and the Today page, the part of D-019 not built (D-017; a sketch in R-001).

**Waits for the owner** besides the proposals (asked 2026-12-25, nothing hangs on it)
- Practice for `column-space-and-rank`: the fifth step of `linear-systems-gate` asks for a basis of the column space, and no practice problem trains it (the review of 2026-12-26). Recommended: a passage in checkpoint 3 or 4 of `count-the-solutions`, and short questions for the skill, which has none. To propose with the next problems.
- Two lines for the approved briefs, learnt from 22 problems: (a) `shorten-steps.md` and its review: 3D figures were seen from behind in four problems, which shows a left-hand rule: check the side with numbers (`draw.View(turn, tilt).page`); (b) `shorten-steps.md`: writers cut briefs to a third and the method with them: two thirds is the aim, and a step nobody can start is worse than one sentence too many. The prompt for a gate (`data/drafts/linalg-batch-7/1-*.md`, model `problems/vectors-gate/`) goes into `problems/briefs/` with them.
- Lines for `compose.md` and `compose-review.md`, learnt from the 16 problems of blocks 6–8 (their prompts in `data/drafts/blocks-6-8/` already said most of it by hand): (a) a brief says what a thing is, never how it is had: formulas that leave only arithmetic go to the page after; (b) no typing example is an answer of any variant, up to sign; (c) try the lazy methods on every variant (a symmetric matrix where a transpose is asked, the mean direction, the farthest sample, equal diagonal entries); (d) a sentence with a count or a comparison is checked by a script on all variants; (e) the taken numbers are read from the locks as committed.
- Helpers for `judge/draw.py` that many agents wrote for themselves, best before the next problems: a gray or colour image from an array, a graph with its own scale on each axis, cells of gray with and without numbers, a histogram, a stacked bar, brackets in captions, stacked sub- and superscripts, `\varepsilon`, a check for words cut off at the edge; and `proof-sheet.mjs`, which at times shoots before the fonts are there. Lists: `data/drafts/cv-short/findings.md`, `data/drafts/briefs-pr42/draw-wishes.md`, `data/drafts/blocks-6-8/agents.txt`.
- Lines for `shorten.md` and `compose.md`, learnt from the 44: (a) a concept that gives the whole solution of an easy problem, or the one line still missing, goes into `after_ac`, linked in the Note; `assumes` is for a tool that only helps; (b) say "slow" where a loop is near the limit and "too slow" only where it fails, since the site judges on the Pi; (c) what the page says one needs to know is linked, whatever its rating.
- Concepts that pages name and the bank lacks: average precision, overfitting, batch normalisation, receptive field, weight initialisation, Taylor approximation, low-rank approximation, Newton's method.
- Branches that can go on their word: every merged `claude/*` and `gpt/*` on GitHub and here (`claude/linalg-last-four` too: its four problems are on `main` in their short form).
- Whether the backups of D-009 run on the laptop: the last note (2026-12-09) said the owner still had to run the setup.

**Small faults in tests, not mended** (found by the writers of the 44; full list `data/drafts/cv-short/findings.md`): `component-boxes` allows 20,000 components, the tests reach 929; `grid-detector` step 2, `wa_every_cell.py` may time out instead of failing on a busy machine, so CI could fail by chance; `integral-image`, `box-filter`, `rectangle-sums` say values in [0, 1] and show larger ones in the Example; no wrong solution for the mistake the Note names in `confusion-matrix`, `gaussian-kernel`, `max-pool`; some points of `ransac-line` lie just outside [0, 100], the noise of `template-ssd` just outside [0, 1]. `/home/glowo/Programming/lunabitat-nhap/` holds a first attempt the owner set aside: take nothing from it, and do not name it to agents.

**Remarks on the gates** come when the owner takes one: then all eight change alike.

**Tools** (dev machine, git-ignored): `data/drafts/linalg-batch-<n>/` and `blocks-6-8/` the prompts as sent, reports, `agents.txt` who did what; `data/drafts/tools/`: `split-review.py` (a report from the transcript, one file per problem), `brief-sheet.py` (briefs without the pages after), `scan-pages.mjs` (every page for broken formulas), `terms.py` and `one-word.py` (Vietnamese terms), `verify-parts.sh`. To mend some day: `proof-sheet.mjs` takes a picture before the fonts are there now and then, and starts a browser for every page.
