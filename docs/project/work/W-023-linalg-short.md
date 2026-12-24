---
id: W-023
kind: work
title: The linear-algebra problems made short (D-022)
summary: A trial on three linear-algebra problems is done and on main (PR 54); the owner judges it, then its brief for multi-step problems is saved and the other problems follow, the four of PR 53 among them.
level: tech
status: blocked
links: [D-022, F-010, F-014, W-016, W-021]
updated: 2026-12-23
---
**Goal**: the owner (2026-12-22, night): no linear-algebra problem had been shortened yet. They chose the two practice problems of `matrix-product` to judge, the skill they learn next, and `split-along-a-line`, which they were solving.

**Trial, on `main`** (PR 54), words and figures: `split-along-a-line` 2448 to 1515, 20 to 14; `rows-and-transposes` 4243 to 2017, 17 to 9; `rotate-about-centre` 4810 to 2479, 18 to 10. New concept `dot-product`. Numbers, answers and locked variants are unchanged.

**The owner's judgement** (2026-12-23): `split-along-a-line`, solved, is good. `rows-and-transposes`, only its first page read so far, had two faults:
1. It says "You need the dot product, and a matrix times a vector" and links neither. So: what a page says the learner needs to know is a button there, whatever its rating.
2. It gives the setting and never says what the problem is for or what one does in it, as `split-along-a-line` does ("In this problem you make that move by hand"). So: one sentence of that kind, still without listing the checkpoints.
   The first try ("where the transpose belongs, and what it does to a product of matrices and to a dot product") was turned down the same day: its second half comes from nowhere for somebody who has not started, and says neither what it is nor why to learn it. It was the list of checkpoints in disguise. The opening shows the whole picture, the most general one, and the goal; the details are found on the way. The second try, one goal ("know where each `.T` goes, and why"), is approved: it is the model for the others.
3. Wished for: a problem named on a page is a link that opens in a new tab, with a mark for solved, tried or not done.

**From solving `split-along-a-line`** (2026-12-24): on checkpoint 2, the distance from a point to a line through $A$ and $B$, the owner got it right by a long way round (the equation of the line, a parallel through the origin, a minimum by derivatives) and wished for a hint button as in Shorts: F-015, proposed. The page's `## Note` ("move every point by the same vector") held the idea, at the bottom, and did not say that the split of the first half does the job.

**Done** on the branch `claude/problem-links` (2026-12-23, pushed with a PR on the owner's word): 3 for every page (`*Title*` in italics, as all 466 mentions are written; `web/src/lib/server/mentions.ts`), 1 and 2 on `rows-and-transposes`, 1 on `rotate-about-centre` (its rule $(AB)x = A(Bx)$ is left to the link to the problem: the concept `matrix-product` tells the lesson of checkpoint 1). Both rules are in the trial brief and in `problems/AUTHORING.md`. The other linear-algebra problems still say "You need …" without buttons: they get them when they are shortened. The rest of `rows-and-transposes` and `rotate-about-centre` still **wait for the owner's judgement**.

**The brief is new**: `shorten-steps.md`, `shorten-steps-review.md`, `count-steps.py` in `data/drafts/briefs-steps/` on the dev machine; once the owner approves the three, into `problems/briefs/` with the prompts as sent (this session's transcript, 2026-12-22, 22:40 to 23:10) and a row in its README. These problems were long from the start, so the page itself is the measure: about two thirds for a brief, half for a page after, one lesson and one figure or two per page.

**Traps**
- Other problems quote a problem's results by its title: grep the title in the bank first, and give the writer the list of facts that must stay.
- `show(p)` values that only cut text used also break the old `*.vi.md` until phase 2.
- One reviewer per one or two problems; let it work two variants by hand from the briefs.

**Next, on the owner's word**: the other linear-algebra problems on `main`: `columns-of-a-matrix`, `mix-two-colours`, `descriptor-angles`, `build-a-transform`, `coordinates-in-a-basis`, `eliminate-by-hand`, `best-fit-by-hand`, `area-scale-and-inverse`, `cross-product-lines`, `one-map-two-bases`, `where-the-camera-stands`, `count-the-solutions`, `straighten-a-frame`, `what-a-fit-can-reach`, `lu-partial-pivoting`, and the gates `vectors-gate`, `linear-maps-gate`, `linear-systems-gate`; then the four of W-016, which go on `main` only once they are short (the owner, 2026-12-23). `response-curve-fit` (2354 words, one page) and other one-page ones take `shorten.md`, measured against their own text.

Before the next new problem is composed, propose a line on D-022 for `problems/briefs/compose.md`, which predates it.

**Tools on the dev machine**, `data/drafts/tools/`: `cdp.mjs` drives a headless browser signed in as the test account (`ANON=1` signed out), `press-links.mjs` opens every concept of the pages named, `verify-parts.sh` checks the whole bank in five parallel parts (about 3 minutes). `web-dev-lan` in `.claude/launch.json` (not committed) serves the LAN, on the owner's request.
