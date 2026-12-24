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

**Waits for the owner**: whether the hints are right, on `split-along-a-line` (solved) and while solving `rows-and-transposes`. If yes: the prompts in `data/drafts/hints/` (`hints.md`, `review.md`, dev machine) go into `problems/briefs/`, F-015 is `shipped`, and the brief of W-023 gets a line on hints, so that a problem gets them as it is shortened.

**Traps**: `rows-and-transposes` is what the owner solves next: do not tell in chat what its checkpoints or hints say. A variant may ask the other way round (`mode`), so a block of hints stands inside each branch.
