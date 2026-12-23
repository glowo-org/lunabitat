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
**Goal**: F-015, on the branch `claude/problem-hints`.

**Done**: marks in the briefs (`<!-- hints -->`, `judge/judge.py` checks them, `web/src/lib/server/markdown.ts` renders them as buttons), the rule in `problems/AUTHORING.md`.

**Next**: a hint writer (Sonnet 5.6, high: it solves each checkpoint first, from sheets without the pages after), then one reviewer (Opus 5.6, xhigh), its patch applied, a look on the dev web. Prompts: `data/drafts/hints/` on the dev machine; once the owner approves the result, into `problems/briefs/`, with a line on hints in the brief of W-023.

**Traps**: `rows-and-transposes` is what the owner solves next: do not tell in chat what its checkpoints or hints say. A variant may ask the other way round (`mode`), so a block of hints stands inside each branch.
