---
id: W-022
kind: work
title: Concept panel, left sidebar, and two short statements as a pilot
summary: The owner's direction of 2026-12-22 (D-022, F-014) - the web shell with a sidebar and a concept panel, a bank of concepts, and contrast-stretch and convex-hull rewritten from the text on main for the owner to judge.
level: tech
status: active
links: [D-022, F-014, W-021]
updated: 2026-12-22
---
Branch `claude/cv-figures` (it holds D-022 and the pages being replaced); nothing pushed.

**Plan**
1. `judge/concepts.py`, `concepts/<id>.py` (TITLE, TEXT, figures as in `_summary.py`), links `[phrase](concept:id)`, `after_ac:` in a problem; the summaries of Shorts are concepts too, under the skill's id. Verify checks them.
2. Web: shell (sidebar, main, panel), `/concepts/<id>`, `open_problems` table (migration 012), See why in the panel, `/dev/concepts` as a proof sheet.
3. Pilot brief (new; into `problems/briefs/` only once the owner approves the result), then agents: concepts and the two pages; a reviewer; fixes and Vietnamese by the agents that wrote.
4. Verify, e2e, look at it on the dev server; the owner judges.

**Traps**: `data-sveltekit-preload-data="hover"` runs loads on hover, so opening a problem is recorded by a POST, not in a load. The page's width is now the width of the middle column: container queries, not media queries.

**Done**: 1 and 2 (917e6ef), looked at in a browser on every page, at 1536, 1000 and 390 px; `web-dev-lan` in `.claude/launch.json` (not committed) serves the LAN on the owner's request. Migration 012 is applied to `lunabitat_dev`.

**Now**: 3. The filled briefs are in the session's scratchpad, `pilot/brief.md` and `pilot/review.md`. Phase 1 runs with three Opus agents (six concepts; contrast-stretch; convex-hull), then one reviewer, then phase 2 by the same agents.
