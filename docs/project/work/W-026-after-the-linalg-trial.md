---
id: W-026
kind: work
title: What the owner wants next, in order (2026-12-24)
summary: Jobs 1 and 2 are on the site, and the first 46 Shorts of job 3; job 4, the roadmaps of the four other subjects, is drafted and waits for the owner (D-024).
level: tech
status: active
links: [W-017, W-021, D-016, D-019, D-022, D-024, F-010, F-015]
updated: 2026-12-25
---
Set by the owner on 2026-12-24, in this order; on 2026-12-25, before a compaction: "go on with W-026". Tell the owner which brief is used before each batch; ask before pushing. **Back to 3 agents at once** (the 8 were for the 22 problems), one reviewer at a time.

1. **Done** (PR 62, merged 2026-12-25): every linear-algebra problem is short, with concepts, hints and new Vietnamese. Deployed, with PR 63.
2. **Done 2026-12-25, on the branch `claude/linalg-eigen`: linear algebra is widened.** 16 new problems that the owner picked: `eigen` (four and `eigen-gate`), `svd` (five and `svd-gate`), `pca` (three by hand, `eigen-patches` in code, and `pca-gate`). Each in both languages, reviewed, with reviewed hints where a problem has steps and is no gate. With them: five concepts (`eigenpairs`, `structure-tensor`, `symmetric-eigen`, `quadratic-forms`, `svd`), ellipses in `draw.py`, a judge that no longer times out a correct solution after fast tests, `proof-sheet.mjs` that cleans up after itself, `response-curve-fit` at 1400. The whole bank is verified, every new problem walked through the web. Merged and deployed 2026-12-25 (PR 64). Prompts, reports and reviews: `data/drafts/blocks-6-8/` (`agents.txt` says who did what). The owner chose the situations of each batch before it was composed; 5 agents at once was for this job only: 3 again now.
3. **Under way: more Shorts** by Opus (W-017): a first batch of 46 is done; the next one is for the skills the owner learns next.
4. **Roadmaps: drafted, waits for the owner (D-024).** The owner put it before more Shorts (2026-12-25). Branch `claude/roadmaps`: `problems/syllabus/signals.md`, `calculus.md`, `probability.md`, `ml.md`, each marked DRAFT; ten skills moved out of `cv.md` with their ids, `phase-correlation` to the topic `matching`, and CV skills name what they lean on in the new subjects (`after:` across subjects blocks nothing on the roadmap page, and a success reviews what it builds on). The page shows the draft on the dev site. The waves of option A: signals `waves` `systems` `fourier` `filters`; calculus `rates` `gradients` `chain` `optimization`; probability `events` `random-variables` `models` `estimation` `information`; ml `examples` `classifiers` `scores` `networks` `training`; last signals `noise`, calculus `integrals`, probability `evidence` `state`, ml `unsupervised` `attention`. After the yes: take DRAFT out, name the subjects in the sidebar's `GROUPS`, a PR, then the ideas of the first wave with `problems/briefs/ideas.md`.
   Seen in `cv.md` and left: it has no vision transformer; the block `attention` of ML would be the way to one.

**Waits for the owner** (asked 2026-12-25, no answer yet, nothing hangs on it)
- Two lines for the approved briefs, learnt from the 22 problems: (a) `shorten-steps.md` and its review: 3D figures were seen from behind in four problems, which shows a left-hand rule: check the side with numbers (`draw.View(turn, tilt).page`); (b) `shorten-steps.md`: writers cut briefs to a third and the method with them: two thirds is the aim, and a step nobody can start is worse than one sentence too many. The prompt for a gate (`data/drafts/linalg-batch-7/1-*.md`, model `problems/vectors-gate/`) goes into `problems/briefs/` with them.
- Branches that can go on their word: every merged `claude/*` and `gpt/*` on GitHub and here (`claude/linalg-last-four` too: its four problems are on `main` in their short form).
- Lines for `compose.md` and `compose-review.md`, learnt from the 16 problems (what the reviewers found again and again; the prompts in `data/drafts/blocks-6-8/` already said most of it by hand): (a) a brief says what a thing is, never how it is had: formulas that leave only arithmetic go to the page after; (b) no typing example is an answer of any variant, up to sign; (c) try the lazy methods on every variant (a symmetric matrix where a transpose is asked, the mean direction, the farthest sample, equal diagonal entries); (d) a sentence with a count or a comparison is checked by a script on all variants; (e) the taken numbers are read from the locks as committed.
- The syllabus says `svd · after: symmetric-eigen`; the new problems use quadratic forms too: `after: symmetric-eigen, quadratic-forms`.
- Helpers for `judge/draw.py` that several composers wrote for themselves (a window of shaded pixels with gradients, coloured squares and Lab colours, names set outside a ring, the lines of a small system): the list in `agents.txt`.

**Remarks on the gates** come when the owner takes one: then all eight change alike.

**Tools of the last job** (dev machine, git-ignored): `data/drafts/linalg-batch-<n>/` the prompts as sent, `agents.txt` in `-1/` who did what; `data/drafts/tools/`: `split-review.py` (a report from the transcript, one file per problem), `brief-sheet.py` (briefs without the pages after), `scan-pages.mjs` (every page for broken formulas), `terms.py` and `one-word.py` (Vietnamese terms), `verify-parts.sh`. To mend some day: `proof-sheet.mjs` takes a picture before the fonts are there now and then, and starts a browser for every page.
