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

**Done**: memory model and view (94b36b6); bank, checks, page, picker and memory feed; 24 questions on `linear-combination`, `matrix-vector`, `transforms-2d`; `web/scripts/e2e-shorts.mjs`.

Reviewed (2026-12-18): an Opus reviewer answered 82 entries blind, all as the keys; its findings are applied. Five questions became another kind in doing so and go with the next review (no `REVIEWER` yet): `find-the-weights`, `split-the-input`, `as-columns`, `quarter-turn`, `matrix-from-images`.

**Next**: ask the owner to push and open the PR (branches `claude/newest-first`, `claude/skill-memory`, `claude/shorts` are stacked; one PR from the last). Migration 009 runs with the deploy. Then fill the pilot to about 100, with a brief for GPT-6.2 Sol on two skills.

**Pilot skills** (owner, 2026-12-18: skills already learnt): the three above, then `integral-image`, `gaussian-kernel`, `nms`, `morphology`, `rank-filter`, `hsv`, `pixel-centres` with `nearest-interpolation` (Opus writes them), `segmentation-metrics` and `otsu` (kept for GPT-6.2 Sol, as a trial against Claude's; the owner keeps GPT-6.3 Astra for ideas).
