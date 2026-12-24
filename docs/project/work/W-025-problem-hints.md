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

**New hints for all of Shorts** (the owner, 2026-12-24: "viết lại đi"), done on the branch `claude/shorts-hints`, not pushed (it holds PRs 59 and 60): 154 questions by three Sonnet agents (high; 154 of 154 own answers right), then one Opus reviewer (xhigh) of these, `iou` and the three problems. 142 of 162 sets were fine; 20 changed, and five checkpoints: hints that pointed at the wrong line on some version, gave the formula with its numbers, or told the step. Prompts: `data/drafts/shorts/prompts-hints/`; `data/drafts/tools/hints-only.py` shows whether only hints changed. Two questions rest on a convention they do not state, asked: `segmentation-metrics/mean-with-empty-classes` (a class in neither map scores 1), `otsu/repeat-every-pixel` (the score uses fractions, so ask for the between-class variance) [say it in both].

**Waits for the owner**: whether the hints of the three problems are right, after `rows-and-transposes`. Then the prompts in `data/drafts/hints/` go into `problems/briefs/`, and a line on hints into the brief of W-023. The owner set no hard limit on the length: the second hint may say more; the 35 words of verify stay.

**Traps**: `rows-and-transposes` is what the owner solves next: do not tell in chat what its checkpoints or hints say. A variant may ask the other way round (`mode`), so a block of hints stands inside each branch.
