---
id: W-023
kind: work
title: The linear-algebra problems made short (D-022)
summary: The owner wants the linear-algebra problems shortened like the CV ones; a trial on three (split-along-a-line, rows-and-transposes, rotate-about-centre) is done and waits for their judgement, with a new brief for multi-step problems.
level: tech
status: blocked
links: [D-022, F-010, F-014, W-016, W-021]
updated: 2026-12-22
---
**Goal**: no linear-algebra problem has been shortened yet (the owner, 2026-12-22, night). They chose the two practice problems of `matrix-product` to judge, the skill they learn next, and `split-along-a-line`, which they are solving.

**Trial, done** on `claude/linalg-short` (with the gate change of F-010 under it), pushed with a PR on the owner's word, words and figures: `split-along-a-line` 2448 to 1515, 20 to 14; `rows-and-transposes` 4243 to 2017, 17 to 9; `rotate-about-centre` 4810 to 2479, 18 to 10. New concept `dot-product`. Numbers, answers and locked variants unchanged, so attempts under way go on.

**The brief is new**: these problems were long from the start, so there is no shorter text to go back to; the page itself is the measure (about two thirds for a brief, half for a page after). Kept in `data/drafts/briefs-steps/` on the dev machine; into `problems/briefs/` once the owner approves the three. Before shortening a problem, grep its title in the bank: other problems quote its results, and those must stay (one page of `where-the-camera-stands` was corrected).

**Next, on the owner's word**: the other linear-algebra problems, then the four of PR 53 (W-016), `response-curve-fit` with `shorten.md`.
