---
id: W-022
kind: work
title: Concept panel, left sidebar, and two short statements as a pilot
summary: The owner's direction of 2026-12-22 (D-022, F-014) - the web shell with a sidebar and a concept panel, a bank of concepts, and contrast-stretch and convex-hull rewritten from the text on main for the owner to judge.
level: tech
status: blocked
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

**Done**: 1 and 2 (917e6ef). 3: six concepts, both statements, one review, fixes and Vietnamese by the agents that wrote. Words: contrast-stretch 152 (main 103, before 520), convex-hull 496 (main 630, before 865), one figure each. Seen in Chrome at 1536, 1000 and 390 px: keyboard, dragging the panel, a shut concept (signed out), See why; `e2e-problems` on both, `e2e-attempt-refs` on vectors-gate. `web-dev-lan` in `.claude/launch.json` (not committed) serves the LAN on the owner's request. Migration 012 is applied to `lunabitat_dev`.

**The owner on the pilot (2026-12-22)**: "much better already"; the folded sidebar must be only its button (done, 7a7bac9); the panel is not good-looking and cannot be reopened once closed, so they asked for working designs to choose from. Three are on a private canvas, https://claude.ai/artifact/1JCQqkRMJbbi5KoustGYem: A a list of the problem's concepts and a way back, B cards in one scroll, C a floating panel with the tabs as a light tree. In all three a button in the top right corner brings the panel back as it was, and with nothing open it lists the problem's concepts.

**Next**: the owner picks a design (or a mix); then build it in `web/src/lib/knowledge/`. The page then has to know its concepts before one is pressed (the links in the statement, shut or not). Whether the two statements are approved as they are is still to be said outright. If so: the briefs (session scratchpad, `pilot/brief.md` and `pilot/review.md`) go into `problems/briefs/`, `problems/AUTHORING.md` §2 and §3 follow D-022, then the other eight CV problems, batch 3, and the four linear-algebra problems of W-016.
