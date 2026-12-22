---
id: W-017
kind: work
title: Short questions pilot (F-012)
summary: The 10-30 second questions of F-012 are built and live with 98 questions on 13 skills; left are the owner's second try, and then how to widen.
level: tech
status: active
links: [F-012, M-009, F-005, D-017, D-021]
updated: 2026-12-23
---
**Goal**: F-012 option A. Serves F-005.

**Where things are**: questions, hints and summaries in `shorts/` (`shorts/README.md`: the rules and who does what; `judge/shorts.py`: the format); page `/shorts`, proof sheet `/dev/shorts`; picking, grading and reports in `web/src/lib/server/shorts.ts`; the memory rules in `web/src/lib/memory/` (M-009); widgets in `web/src/lib/widgets/`, what they compute in `calc.ts`. Walk: `web/scripts/e2e-shorts.mjs`.

**Done** (2026-12-18): PRs #46 (memory view, shorts, newest-first list), #47 (GPT-6.2 Sol's 16 questions) and #48 (hints, See why with widgets, how sure, dragging, reports; migrations 010 and 011) are merged. PR #49 brought the See why fixes and the statistics page (F-013). All are live on the Pi.

**Credits** (the owner, 2026-12-22): the page names the model that wrote a question, faint in the bottom right corner of the card, once it is answered. Not the reviewer (the owner), nor who wrote the hints; the summaries hold no author.

**See why, second reader** (2026-12-18): an Opus reviewer found 18 things in the widgets (six real faults, no wrong number in the texts) and a fresh Opus agent applied them, checking the problem pages with LinearMap and the page after a right answer too. The two widgets it had left, Vectors and LinearMap, are finished (PR #50).

**Next: widen the bank** (the owner, 2026-12-22): (1) a prompt for GPT-6.2 Sol, which the owner sends; (2) then an Opus agent for more. The skills of the two must not overlap; always review (`shorts/README.md`: one agent, one job).
- **GPT-6.2 Sol handed in its 32 questions** (2026-12-23) on `border-handling`, `scatter-add`, `histogram`, `iou`; its commits are on the local branch `claude/shorts-borders-counting-iou`, the machine checks pass. Prompt: `data/drafts/shorts/brief-gpt-6.2-sol-2.md`.
- **Under way**, one agent after the other, with the prompts of 2026-12-18 word for word but for names, numbers and paths: (1) hints; (2) summaries of `border-handling`, `scatter-add`, `iou` (no earlier prompt: a new one after that of the concepts); (3) one review of questions, hints and summaries, with the concept `histogram`; then the review is applied. The prompts are in `data/drafts/shorts/prompts-2026-12-23/` (`old-*`: as sent on 2026-12-18). Hints and summaries done and committed; the reviewer (`review.md`, put together from the three old ones) is next. Its patch goes to a fresh Opus agent with the two notes of the summary writer: one Vietnamese word for "kernel" (`right-neighbour-at-the-edge`, `same-size-padding` say "nhân"), and `count-at-a-side` "reaches only the top edge". Once the owner approves the result, save these prompts in `problems/briefs/`.
- Proposed for Opus after that: `separable-filter`, `sliding-windows`, `cross-correlation`, `image-moments` (learnt, and some want figures); then `dot-product`, `vector-projection`, `matrix-product`, `transpose` as the owner solves their problems.
- Trained but without questions, linear algebra (the owner is learning `matrix-product`): `dot-product`, `vector-projection`, `cross-product`, `matrix-product`, `transpose`, `elimination`, `rank-nullspace`, `matrix-inverse`, `determinant`, then blocks 4 and 5. In CV about sixty; most problems train `border-handling`, `cnn-training`, `homogeneous-coordinates`, `cross-correlation`, `scatter-add`, `image-gradient`, `histogram`, `iou`. Thin: `nearest-interpolation` 4, `pixel-centres` 6; the others have 8. Ask the owner which first.
- A skill that has a concept of its name in `concepts/` needs no `_summary.py` (settled 2026-12-23): `broadcasting`, `connected-components`, `convolution-theorem`, `cross-correlation`, `dot-product`, `histogram`, `homogeneous-coordinates`, `least-squares`.
- New since the last brief: `ALSO` in a summary; everything written for agents is in English; a gate no longer makes a skill learnt (F-010), so fewer skills may be asked than before.

**What was learnt**:
- A second reader pays for code as well as for text: the widgets looked right at rest, and the faults came after two or three presses, at the end of a slider, or with a finger. A fix can bring a fault back (`disabled` drops the focus), so the one who applies walks the page again.
- An AC weeks ago does not mean the idea stuck: the owner had forgotten opening, and the question did not say plainly what was there.
- GPT-6.2 Sol against Opus (small sample): no wrong key from either; questions that had to be fixed 3 of 16 against 14 of 87. GPT is weaker at figures, which it cannot see, and at keys that stand out. A review of 16 questions costs two thirds of one of 63.
- A hint writer who answers first finds questions that rest on an unstated rule, which two reviews had missed.

**Tools** (dev machine, git-ignored): `data/drafts/tools/` (`shot-as-user.mjs`, `new-ui.mjs` drives the page, `clean.mjs` removes the test account's answers on dev, `day1.ts` simulates a first session from production history), `data/drafts/stats/` (F-013: the mockups; `seed.mjs` makes and drops throwaway dev accounts with the owner's exported history, a busy year and nothing, `shoot.mjs` takes pictures of the page as one of them), `data/drafts/shorts/` (the brief for GPT-6.2 Sol, `widgets-walk.mjs`, the review patches).
