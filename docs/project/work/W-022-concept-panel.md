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
Branch `claude/cv-figures` (it holds D-022 and the pages being replaced), pushed with a PR (2026-12-22, night). Merging it runs migration 012 on production.

**Plan**
1. `judge/concepts.py`, `concepts/<id>.py` (TITLE, TEXT, figures as in `_summary.py`), links `[phrase](concept:id)`, `after_ac:` in a problem; the summaries of Shorts are concepts too, under the skill's id. Verify checks them.
2. Web: shell (sidebar, main, panel), `/concepts/<id>`, `open_problems` table (migration 012), See why in the panel, `/dev/concepts` as a proof sheet.
3. Pilot brief (new; into `problems/briefs/` only once the owner approves the result), then agents: concepts and the two pages; a reviewer; fixes and Vietnamese by the agents that wrote.
4. Verify, e2e, look at it on the dev server; the owner judges.

**Traps**: `data-sveltekit-preload-data="hover"` runs loads on hover, so opening a problem is recorded by a POST, not in a load. The page's width is now the width of the middle column: container queries, not media queries.

**Done**: 1 and 2 (917e6ef). 3: six concepts, both statements, one review, fixes and Vietnamese by the agents that wrote. Words: contrast-stretch 152 (main 103, before 520), convex-hull 496 (main 630, before 865), one figure each. Seen in Chrome at 1536, 1000 and 390 px: keyboard, dragging the panel, a shut concept (signed out), See why; `e2e-problems` on both, `e2e-attempt-refs` on vectors-gate. `web-dev-lan` in `.claude/launch.json` (not committed) serves the LAN on the owner's request. Migration 012 is applied to `lunabitat_dev`.

**The owner (2026-12-22)** approved the pilot, the two statements included, and chose design B for the panel without a tree: every concept a card of its own, several at once; pressing one that is there moves to its card; with the last card closed the panel is gone. Built in `web/src/lib/knowledge/`; the folded sidebar is only its button. The designs: https://claude.ai/artifact/1JCQqkRMJbbi5KoustGYem.

The briefs are in `problems/briefs/` (`shorten*.md`, `tools/`), and `problems/AUTHORING.md` §2 and §3 have the rule (**Focus**). The pilot's agents read §2 before that paragraph was there; `shorten.md` is unchanged and wins where the two differ. After the agents, only "dây chun" became "dây thun" in two concepts by hand. The headless-browser helper is `data/drafts/tools/cdp.mjs` on the dev machine.

**Next**, on the owner's word: the other eight CV problems of W-021 with `shorten.md`; then batch 3, and the four linear-algebra problems of W-016. Before the next new problem is composed, propose a line on D-022 for `problems/briefs/compose.md`, which predates it.
