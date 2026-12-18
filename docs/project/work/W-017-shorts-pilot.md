---
id: W-017
kind: work
title: Short questions pilot (F-012)
summary: The 10-30 second questions of F-012 are built and live with 98 questions on 13 skills; left are the review of See why, the owner's second try, and then how to widen.
level: tech
status: active
links: [F-012, M-009, F-005, D-017, D-021]
updated: 2026-12-18
---
**Goal**: F-012 option A. Serves F-005.

**Where things are**: questions, hints and summaries in `shorts/` (`shorts/README.md`: the rules and who does what; `judge/shorts.py`: the format); page `/shorts`, proof sheet `/dev/shorts`; picking, grading and reports in `web/src/lib/server/shorts.ts`; the memory rules in `web/src/lib/memory/` (M-009); widgets in `web/src/lib/widgets/`, what they compute in `calc.ts`. Walk: `web/scripts/e2e-shorts.mjs`.

**Done** (2026-12-18): PRs #46 (memory view, shorts, newest-first list), #47 (GPT-6.2 Sol's 16 questions) and #48 (hints, See why with widgets, how sure, dragging, reports; migrations 010 and 011) are merged. All are live on the Pi.

**Running when this was written**: a reviewer agent (Opus, high) on See why, the thirteen summaries and ten widgets. It reports as a message and leaves a patch in the scratchpad, `review-why/fix.diff`. It uses the dev server `web-dev` (port 5173): stop that when it is done. If it was lost: start it again; the checks are correctness in odd states, the conventions of the text and the problems, the first glance, mouse, touch and keyboard, labels in both languages, length.

**Next**:
1. Read its findings, hand them to a **fresh agent** to apply (the owner: one makes, another checks; this session plans, it does not do the repeated work), check, commit.
2. Branch `claude/working-rule` (from main, not pushed) holds the working rule and these notes; the fixes go on it. Ask before pushing.
3. The owner tries the new Shorts for some days. Then decide how to widen: more skills they have learnt, larger batches (40 to 60 questions) to GPT-6.2 Sol, always with a review.

**What was learnt**:
- An AC weeks ago does not mean the idea stuck: the owner had forgotten opening, and the question did not say plainly what was there.
- GPT-6.2 Sol against Opus (small sample): no wrong key from either; questions that had to be fixed 3 of 16 against 14 of 87. GPT is weaker at figures, which it cannot see, and at keys that stand out. A review of 16 questions costs two thirds of one of 63.
- A hint writer who answers first finds questions that rest on an unstated rule, which two reviews had missed.

**Tools** (dev machine, git-ignored): `data/drafts/tools/` (`shot-as-user.mjs`, `new-ui.mjs` drives the page, `clean.mjs` removes the test account's answers on dev, `day1.ts` simulates a first session from production history), `data/drafts/stats/` (the F-013 mockups: `mk.py` and a page each, the owner's history as `stats.json`, `local.mjs` renders them without the canvas), `data/drafts/shorts/` (the brief for GPT-6.2 Sol, `widgets-walk.mjs`, the review patches).
