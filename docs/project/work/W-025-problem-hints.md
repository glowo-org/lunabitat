---
id: W-025
kind: work
title: Hints on the checkpoints of three linear-algebra problems (F-015)
summary: The hint button is built; a trial on split-along-a-line, rows-and-transposes and rotate-about-centre is written and reviewed by agents, then the owner judges it before other problems get hints.
level: tech
status: active
links: [F-015, W-023]
updated: 2026-12-24
---
**Goal**: F-015, on the branch `claude/problem-hints`, pushed with a PR on the owner's word (2026-12-24).

**Done**: marks in the briefs (`<!-- hints -->`, `judge/judge.py` checks them, `web/src/lib/server/markdown.ts` renders them as buttons), the rule in `problems/AUTHORING.md`.

The hints are written (Sonnet 5.6, high: 40 of 40 own answers right before it read a page after).

An Opus reviewer (xhigh) solved every checkpoint first, all right, and its patch is applied: two hints spoke of a note that stands below the button, one gave a false reason, one obstacle had no hint. The button was tried with mouse and keyboard at 1500 and 390 px, and in a real attempt.

**The owner's judgement** (2026-12-24): the first hints were too long and explained too much. A hint shows one idea in a few words (F-015). Rewritten by the orchestrator after the owner's two examples: the three problems, and `shorts/iou` as a trial for Shorts. No agent has read the new ones.

**Under way** (the owner, 2026-12-24: "viết lại đi"): new hints for the other 154 questions of Shorts, on the branch `claude/shorts-hints` (it holds PRs 59 and 60, both open). Three Sonnet agents (high) write, each its own skills, then one Opus reviewer (xhigh). Prompts and what is filled in: `data/drafts/shorts/prompts-hints/`. Written (154 of 154 own answers right); the review is under way (`review.md`), of these, of `iou` and of the three problems. At the end: take the remark on `iou` out of `shorts/README.md`. Two questions rest on a convention they do not state, for the owner or a later batch: `segmentation-metrics/mean-with-empty-classes` (a class in neither map scores 1), `otsu/repeat-every-pixel` (the score uses fractions, so ask for the between-class variance).

**Waits for the owner**: whether the hints of the three problems are right, after `rows-and-transposes`. Then the prompts in `data/drafts/hints/` go into `problems/briefs/`, and a line on hints into the brief of W-023. The owner set no hard limit on the length: the second hint may say more; the 35 words of verify stay.

**Traps**: `rows-and-transposes` is what the owner solves next: do not tell in chat what its checkpoints or hints say. A variant may ask the other way round (`mode`), so a block of hints stands inside each branch.
