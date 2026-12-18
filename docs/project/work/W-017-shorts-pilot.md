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

PR #47 merged. **The owner's first try (2026-12-18)** ended in a new design (F-012), on branch `claude/shorts-reminders`:
- before the answer, one to three hints (`HINTS`), each giving away more; after it, "See why": a short summary of the skill (`_summary.py`) and the problems it was learnt with;
- a right answer is rated: knew it, not quite sure, lucky guess (a guess counts as a miss);
- a question can be reported at any time: not understood, never learnt, wrong (`short_reports`);
- order questions are boxes to drag;
- pictures only where words are not enough (the morphology questions are rewritten by that rule).
Migrations 010 and 011. One agent, one job (the owner): questions, hints and review by different agents (`shorts/README.md`).

The hints of all 98 were then written by a hint writer, who found five questions resting on a rule their text did not give, and reviewed with the summaries and the changed questions by a third agent (30 blind entries, no wrong key); all applied (2026-12-18).

"See why" has something to play with on ten skills (the owner, 2026-12-18: better than words alone); `nms`, `rank-filter` and `segmentation-metrics` are text, a procedure or a count.

**Next**:
1. PR (asks first). Migrations 010 and 011 run with the deploy.
2. The owner tries it again; then decide how to widen (F-012).

**Pilot skills** (owner, 2026-12-18: skills already learnt): the three above, then `integral-image`, `gaussian-kernel`, `nms`, `morphology`, `rank-filter`, `hsv`, `pixel-centres` with `nearest-interpolation` (Opus writes them), `segmentation-metrics` and `otsu` (written by GPT-6.2 Sol, as a trial against Claude's; the owner keeps GPT-6.3 Astra for ideas).
