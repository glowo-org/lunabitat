---
id: W-017
kind: work
title: Short questions pilot (F-012)
summary: The 10-30 second questions of F-012 are built and live with 98 questions on 13 skills; left are a small clean-up of two widgets, the owner's second try, and then how to widen.
level: tech
status: active
links: [F-012, M-009, F-005, D-017, D-021]
updated: 2026-12-19
---
**Goal**: F-012 option A. Serves F-005.

**Where things are**: questions, hints and summaries in `shorts/` (`shorts/README.md`: the rules and who does what; `judge/shorts.py`: the format); page `/shorts`, proof sheet `/dev/shorts`; picking, grading and reports in `web/src/lib/server/shorts.ts`; the memory rules in `web/src/lib/memory/` (M-009); widgets in `web/src/lib/widgets/`, what they compute in `calc.ts`. Walk: `web/scripts/e2e-shorts.mjs`.

**Done** (2026-12-18): PRs #46 (memory view, shorts, newest-first list), #47 (GPT-6.2 Sol's 16 questions) and #48 (hints, See why with widgets, how sure, dragging, reports; migrations 010 and 011) are merged. All are live on the Pi.

**See why, second reader** (2026-12-18): an Opus reviewer found 18 things in the widgets (six real faults, no wrong number in the texts) and a fresh Opus agent applied them, checking the problem pages with LinearMap and the page after a right answer too.

**Next**:
1. Branch `claude/statistics` (from main, not pushed) holds the working rule, the See why fixes, the statistics page (F-013) and these notes: one PR. Ask before pushing. `claude/working-rule` is its older part and can go.
2. Left from that review, by an agent plus a reviewer, together with the draw.py helpers of W-016: `Vectors.svelte` needs the `hold` fix LinearMap got (a finger on the picture blocks scrolling); Vectors and LinearMap show English labels on Vietnamese problem pages, because `figures.py` passes none.
3. The owner tries the new Shorts for some days. Then decide how to widen: more skills they have learnt, larger batches (40 to 60 questions) to GPT-6.2 Sol, always with a review.

**What was learnt**:
- A second reader pays for code as well as for text: the widgets looked right at rest, and the faults came after two or three presses, at the end of a slider, or with a finger. A fix can bring a fault back (`disabled` drops the focus), so the one who applies walks the page again.
- An AC weeks ago does not mean the idea stuck: the owner had forgotten opening, and the question did not say plainly what was there.
- GPT-6.2 Sol against Opus (small sample): no wrong key from either; questions that had to be fixed 3 of 16 against 14 of 87. GPT is weaker at figures, which it cannot see, and at keys that stand out. A review of 16 questions costs two thirds of one of 63.
- A hint writer who answers first finds questions that rest on an unstated rule, which two reviews had missed.

**Tools** (dev machine, git-ignored): `data/drafts/tools/` (`shot-as-user.mjs`, `new-ui.mjs` drives the page, `clean.mjs` removes the test account's answers on dev, `day1.ts` simulates a first session from production history), `data/drafts/stats/` (F-013: the mockups; `seed.mjs` makes and drops throwaway dev accounts with the owner's exported history, a busy year and nothing, `shoot.mjs` takes pictures of the page as one of them), `data/drafts/shorts/` (the brief for GPT-6.2 Sol, `widgets-walk.mjs`, the review patches).
