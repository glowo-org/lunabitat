---
id: W-017
kind: work
title: Short questions pilot (F-012)
summary: Build the 10-30 second questions of F-012 end to end (bank, verify, page, picker, memory) and fill a pilot of about 100, then let the owner try it for a week or two before widening.
level: tech
status: active
links: [F-012, M-009, F-005, D-017, D-021]
updated: 2026-12-18
---
**Goal**: F-012 option A. Serves F-005.

**Design**:
- `shorts/<skill>/<name>.py`, one file per question: `KIND` (choice, multi, number, order, line), `make(rng)`, texts in English and Vietnamese, named slips for tempting wrong answers, `check(p)` as a second way to the answer. `judge/shorts.py` renders 12 versions of each; `judge.py shorts` hands them to the web, `judge.py verify` checks them.
- The web keeps the keys and grades at once (no worker). `short_answers` stores every answer with its visible time.
- Rules in `web/src/lib/memory/`: one wrong answer alone counts for nothing; it brings a second question on that skill later. Slow is relative to the learner's own pace. Guessable kinds weigh less. Only learnt skills are asked.
- Page `/shorts`; `/dev/shorts` shows every question with its key, for authors and reviewers.

**Done**: memory model and view; bank, checks, page, picker and memory feed; `web/scripts/e2e-shorts.mjs`; 82 questions on 11 skills, all written by Opus and reviewed by another Opus that answered them blind first (82 and 106 entries, no wrong key); the findings are applied. A simulated first session on the owner's production history: 8 faded skills, none left after 25 questions, about 9 minutes.

PR #46 merged and deployed (2026-12-18). GPT-6.2 Sol then wrote 16 questions on `segmentation-metrics` and `otsu` from a brief, checked and reviewed the same way (48 entries blind, no wrong key), on branch `claude/shorts-metrics-otsu`: 98 questions on 13 skills.

**GPT-6.2 Sol against Opus** (small sample): no wrong key from either. Questions that had to be fixed: 3 of 16 for GPT, 14 of 87 for Opus; that should be fixed: about half against a quarter. GPT's typical faults: figures it cannot look at, and keys that stand out without the skill; its ideas are good. The review costs about the same for 16 questions as two thirds of the one for 63, so hand out larger batches.

**Next**:
1. The owner's OK to push and open the PR for the 16.
2. The owner tries Shorts for a week or two; then decide how to widen (F-012).

**Pilot skills** (owner, 2026-12-18: skills already learnt): the three above, then `integral-image`, `gaussian-kernel`, `nms`, `morphology`, `rank-filter`, `hsv`, `pixel-centres` with `nearest-interpolation` (Opus writes them), `segmentation-metrics` and `otsu` (written by GPT-6.2 Sol, as a trial against Claude's; the owner keeps GPT-6.3 Astra for ideas).
