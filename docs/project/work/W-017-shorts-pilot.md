---
id: W-017
kind: work
title: Short questions pilot (F-012)
summary: The 10-30 second questions of F-012 are live, 162 on 21 skills, all with short hints (PR 61); next GPT writes 70 more on ten learnt skills (two prompts are ready), then Opus.
level: tech
status: active
links: [F-012, M-009, F-005, D-017, D-021]
updated: 2026-12-24
---
**Goal**: F-012 option A. Serves F-005.

**Where things are**: questions, hints and summaries in `shorts/` (`shorts/README.md`: the rules and who does what; `judge/shorts.py`: the format); page `/shorts`, proof sheet `/dev/shorts`; picking, grading and reports in `web/src/lib/server/shorts.ts`; the memory rules in `web/src/lib/memory/` (M-009); widgets in `web/src/lib/widgets/`, what they compute in `calc.ts`. Walk: `web/scripts/e2e-shorts.mjs`.

**Done** (2026-12-18): PRs #46 (memory view, shorts, newest-first list), #47 (GPT-6.2 Sol's 16 questions) and #48 (hints, See why with widgets, how sure, dragging, reports; migrations 010 and 011) are merged. PR #49 brought the See why fixes and the statistics page (F-013). All are live on the Pi.

**Credits** (the owner, 2026-12-22): the page names the model that wrote a question, faint in the bottom right corner of the card, once it is answered. Not the reviewer (the owner), nor who wrote the hints; the summaries hold no author.

**See why, second reader** (2026-12-18): an Opus reviewer found 18 things in the widgets (six real faults, no wrong number in the texts) and a fresh Opus agent applied them, checking the problem pages with LinearMap and the page after a right answer too. The two widgets it had left, Vectors and LinearMap, are finished (PR #50).

**Next: widen the bank** (the owner, 2026-12-22): (1) a prompt for GPT-6.2 Sol, which the owner sends; (2) then an Opus agent for more. The skills of the two must not overlap; always review (`shorts/README.md`: one agent, one job).
- **The second batch is done** (2026-12-23), merged with PR 56: 32 questions on `border-handling`, `scatter-add`, `histogram`, `iou` (28 by GPT-6.2 Sol, 4 rewritten or replaced by Opus 5.6), hints, three summaries, a widget with two boxes. GPT's branch is `gpt/shorts-borders-counting-iou` on GitHub: it can go now, on the owner's word.
- Its prompts are saved in `problems/briefs/shorts-*.md` (the owner merged the result), with the author's prompt for an agent here, which asks for figures and leaves the rest as GPT had it.
- **The third batch is done** (the owner chose linear algebra, 2026-12-23), on the branch `claude/shorts-linalg`, pushed with a PR on the owner's word: 32 questions on `dot-product`, `vector-projection`, `matrix-product`, `transpose`, all by Opus 5.6, hints by Sonnet 5.6, three summaries, the squared distance in the concept `dot-product`. Models (the owner, 2026-12-23): author and summaries Opus 5.6, effort high; the one who answers first and writes the hints Sonnet 5.6, high; every reviewer, the second reader too, Opus 5.6, xhigh. Two blind reads, 124 of 124 and 24 of 24; nothing false in the questions as written, four changed because the answer kept one shape or the text was unclear. Sonnet's hints: 32 of 32 answered right, none had to be replaced. Filled-in prompts: `data/drafts/shorts/prompts-linalg/`.
- **Next, job 3 of W-026** (the owner, 2026-12-24): skills they have learnt with no or few questions, then the skills they learn next. **GPT first; Opus only when GPT is done.** From production that day, learnt: 15 skills without a question, 2 thin ones.
  - **GPT, two prompts ready to send**, each to a new chat, together or one after the other: `data/drafts/shorts/brief-gpt-6.2-sol-3a.md` (38 questions: `broadcasting`, `sliding-windows`, `fancy-indexing`, `dtype-care` 8 each, `shifted-slices` 6; branch `gpt/shorts-numpy-craft`; the check prints 42 errors) and `…-3b.md` (32: `confusion-matrix` 8, `region-stats`, `luma`, `pooling`, `vector-branches` 6 each; branch `gpt/shorts-counts-and-colour`; 37 errors). They are the approved prompt with other skills, and new: 6 questions for a narrow skill, and the four faults of the last batches. All they read is on `main`.
  - **GPT handed both in (2026-12-24)**: 70 questions as asked, `verify-shorts` prints exactly the 79 errors that wait for hints and summaries. Both are merged, locally, into `claude/shorts-gpt-3` (from `main`), a worktree of its own (`git worktree list`), because agents rewrite problems in the main checkout. Prompts of the two hint writers (3a: 38 questions, 3b: 32): `data/drafts/shorts-gpt-3/`; all 70 have hints now (uncommitted in the worktree). What they found wrong in questions: `for-the-review.md` there. The nine summaries (three widgets), the review and its patch are done (2026-12-25): 69 of 70 agreed blind, three questions had to be fixed, two were written anew; a second reader has the 30 that changed. Summaries in two parts, 3a then 3b (both touch `calc.ts`), then one reviewer. The dev server of the worktree is `web-dev-shorts` (port 5174, no worker).
  - When GPT hands in: hints (Sonnet, high), summaries (Opus, high; not for `broadcasting`), review (Opus, xhigh), its patch, a second reader; `problems/briefs/shorts-*.md`.
  - **Then Opus**, where pictures help: `cross-correlation`, `separable-filter`, `image-moments`, `image-pyramid`, `color-segmentation` (learnt); `nearest-interpolation` (4 now) and `pixel-centres` (6) up to 8; then what the owner learns next: `cross-product`, `elimination`, `determinant`, `matrix-inverse`, `rank-nullspace`, and in CV `image-gradient`, `intensity-stretch`, `laplacian`, `homogeneous-coordinates`, `pinhole-camera`.
- A skill that has a concept of its name in `concepts/` needs no `_summary.py` (settled 2026-12-23): `broadcasting`, `connected-components`, `convolution-theorem`, `cross-correlation`, `dot-product`, `histogram`, `homogeneous-coordinates`, `least-squares`.
- New since the last brief: `ALSO` in a summary; everything written for agents is in English; a gate no longer makes a skill learnt (F-010), so fewer skills may be asked than before.

**Reported by the owner on production** (read from `short_reports` over SSH, read-only, 2026-12-23), both right:
- `dot-product/nearest-row`: "what is a descriptor?" The question used a concept they had never met, and neither it nor See why explained it, so they could not even understand what was asked. It has nothing to do with knowing the dot product, which they do (the owner, 2026-12-24). Same word in `more-contrast`; `nearest-by-which-ruler` had "query" and "candidates" from there.
- `histogram/uneven-first-bin`: the reason, "every integer below 256 divided by 5", reads two ways.
Mended on the branch `claude/shorts-reports`, pushed with a PR on the owner's word: those four, and `cosine-of-a-pair` says what a cosine similarity is. An Opus reader at xhigh, told to read as somebody who had solved `split-along-a-line` and nothing else on dot products, answered 25 of 25 and found six more places such a learner could not follow, which two reviewers without that role had passed. [Propose to the owner before the next batch: `shorts-review.md` and `shorts-reread.md` ask for every term of a question that is not explained in it, nor in See why, nor sure to have been met.] The questions of all 21 skills were then read for concepts their reader may not have met: no other. D-023, which blamed the way skills are counted, was a wrong diagnosis of mine and is rejected.

**Hints** (the owner, 2026-12-24): all 162 sets rewritten short, one idea in a few words, PR 61; the brief of the writer is `problems/briefs/shorts-hints.md`, of their review `shorts-hints-review.md`. The owner's reports on production are read over SSH, read-only (`short_reports`); nothing announces a new one.

**What was learnt**:
- A question may use only concepts its reader has met for certain; any other is left out, or explained where it stands. Blind readers who know everything do not notice such a word.
- A second reader pays for code as well as for text: the widgets looked right at rest, and the faults came after two or three presses, at the end of a slider, or with a finger. A fix can bring a fault back (`disabled` drops the focus), so the one who applies walks the page again.
- An AC weeks ago does not mean the idea stuck: the owner had forgotten opening, and the question did not say plainly what was there.
- GPT-6.2 Sol against Opus (small sample): no wrong key from either; questions that had to be fixed 3 of 16 against 14 of 87. GPT is weaker at figures, which it cannot see, and at keys that stand out. A review of 16 questions costs two thirds of one of 63.
- A `check` that measures what each option says, by its text, catches a key that was swapped; one that tests a fixed list does not. In Vietnamese, "nằm ngay trên" reads as touching.
- GPT's 32 questions of the second batch: again no wrong key in 128 blind answers. Weak were wrong lines that stood out, answers that were the same on every version, and 15 of 18 numbers without a slip.
- A hint writer who answers first finds questions that rest on an unstated rule, which two reviews had missed.

**Tools** (dev machine, git-ignored): `data/drafts/tools/` (`short-sheet.py` prints questions without keys, `walk-shorts.mjs` answers whole skills on the dev web and removes the answers, `shot-as-user.mjs`, `new-ui.mjs` drives the page, `clean.mjs` removes the test account's answers on dev, `day1.ts` simulates a first session from production history), `data/drafts/stats/` (F-013: the mockups; `seed.mjs` makes and drops throwaway dev accounts with the owner's exported history, a busy year and nothing, `shoot.mjs` takes pictures of the page as one of them), `data/drafts/shorts/` (the brief for GPT-6.2 Sol, `widgets-walk.mjs`, the review patches).
