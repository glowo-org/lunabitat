---
id: W-025
kind: work
title: Hints on the checkpoints of three linear-algebra problems (F-015)
summary: The hint button is built; a trial on split-along-a-line, rows-and-transposes and rotate-about-centre is written and reviewed by agents, then the owner judges it before other problems get hints.
level: tech
status: blocked
links: [F-015, W-023]
updated: 2026-12-24
---
**Goal**: F-015, on the branch `claude/problem-hints`, pushed with a PR on the owner's word (2026-12-24).

**Done**: marks in the briefs (`<!-- hints -->`, `judge/judge.py` checks them, `web/src/lib/server/markdown.ts` renders them as buttons), the rule in `problems/AUTHORING.md`.

The hints are written (Sonnet 5.6, high: 40 of 40 own answers right before it read a page after).

An Opus reviewer (xhigh) solved every checkpoint first, all right, and its patch is applied: two hints spoke of a note that stands below the button, one gave a false reason, one obstacle had no hint. The button was tried with mouse and keyboard at 1500 and 390 px, and in a real attempt.

**The owner's judgement** (2026-12-24): the first hints were too long and explained too much. A hint shows one idea in a few words (F-015). Rewritten by the orchestrator after the owner's two examples: the three problems, and `shorts/iou` as a trial for Shorts. No agent has read the new ones.

**Waits for the owner**: whether the short ones are right. Then: the hints of the other 20 skills of Shorts, 154 questions, by a Sonnet agent with the new `problems/briefs/shorts-hints.md`, reviewed; no hard limit on the length (the owner: the second hint may be longer), the 35 words of verify stay; the prompts in `data/drafts/hints/` into `problems/briefs/`; a line on hints in the brief of W-023.

**Traps**: `rows-and-transposes` is what the owner solves next: do not tell in chat what its checkpoints or hints say. A variant may ask the other way round (`mode`), so a block of hints stands inside each branch.
