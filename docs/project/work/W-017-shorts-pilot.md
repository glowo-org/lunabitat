---
id: W-017
kind: work
title: Short questions (F-012), the bank goes on growing
summary: 325 questions across 42 skills. The 116 questions flagged by the D-034 audit have been revised and independently reviewed. IS-005 is resolved locally.
level: tech
status: active
links: [F-012, M-009, F-005, D-017, D-021, W-026]
updated: 2026-12-31
---
**Goal**: F-012 option A. Serves F-005. Rules and who does what: `shorts/README.md`; format: `judge/shorts.py`; prompts: `problems/briefs/shorts-*.md`; page `/shorts`, proof sheet `/dev/shorts`; memory rules M-009.

**Done**: PRs 46 to 50, 56, 57, 59, 61, 63 (70 questions by GPT-6.2 Sol) and 65 (2026-12-25, the first 46 by Opus 5.6). The briefs of the last batch as sent, with every report: `data/drafts/shorts-opus-1/`. Left as seen: `color-segmentation/rule-for-a-mixed-colour` is yellow in 6 of 12 versions, `image-pyramid/one-level-in-code` has its last line wrong in 3 of 6.

**PR #76** (2026-12-30): first Codex batch in `data/drafts/shorts-codex-1/`, eight new questions each on image-gradients, local-statistics, interpolation and image-pyramids. Preserve the ten existing questions and use the existing concept and summaries. Branch `codex/shorts-1`. Review and independent reread complete, including the two D-034 checks. The new content passed verify-shorts, rendering and answer checks. See IS-005 for issues with pre-existing explanations. Read `agents.txt` for the checks and reports.

**D-034 review complete** (2026-12-30): 293 pre-PR questions, all 42 skills. One blind Vietnamese version each and 2,846 saved versions compared with source. Two Markdown figure names gave clues on the blind sheet. Use neutral figure references next time. Recommendations: 177 keep, 86 rewrite only, 16 retag only, 14 both. See `data/drafts/shorts-recall-1/agents.txt`, `audit.tsv` and `ket-qua-soat-293.md`. The owner approved revisions, IS-005 and independent review on 2026-12-30.

**Revisions completed locally** (2026-12-31): 116 questions fixed in three independently reviewed groups. The IDs, main skills and SEED values are preserved. Thirty questions have updated ALSO lists. Twenty-five changed format and 18 now have fewer variants. IS-005 corrected four explanations and two widgets. Checks covered 325 questions, 94 concepts, 11,000 extra generator inputs, 2,328 bilingual renders, 11,078 grading checks and 512 answers via the built dev app. Static layout passed at 360 and 680 px. The two widgets were exercised in a browser fixture. Full interactive Shorts navigation was unavailable. See `data/drafts/shorts-fix-1/agents.txt`. IS-006 covers the effect of changing questions on Submissions review.

**Owner feedback** (2026-12-30, D-034): check `region-properties/width-or-height`, `vectorized-conditionals/first-max-branch`, and the original `image-pyramids` questions. A reader can answer by counting, or use the rule stated in the question. A mixed item gives credit to every skill. The owner approved both checks in the review and reread briefs. Keep the author guide and M-009 unchanged.

**Next** (job 4 of W-026), where pictures help:
- what the owner learns next: `cross-product`, `elimination`, `determinant`, `matrix-inverse`, `rank-nullspace`; in CV `image-gradient`, `intensity-stretch`, `laplacian`, `homogeneous-coordinates`, `pinhole-camera`. Read production again first (solved problems, `short_reports`), over SSH, read-only.
- A skill with a concept of its name in `concepts/` needs no `_summary.py`: now also `cross-product`, `elimination`, `matrix-inverse`, `basis`, `rank-nullspace`, `orthogonal-matrix`, `gram-schmidt`.
- The skills have the names of the new maps (D-027) since 2026-12-26; a question that moved keeps its numbers by `SEED`.

**Trial with the new goals** (the owner, 2026-12-26: GPT is to thicken the bank with the new formats): 16 questions for GPT-6.2 Sol, four per skill for `broadcasting`, `confusion-matrix`, `convolution-2d`, `non-maximum-suppression`: break it, judge a claim, the next step, one change. The kinds there are (`choice`, `multi`) hold them, so `main` is enough. Prompt: `data/drafts/shorts/brief-gpt-6.2-sol-4.md`, beside the earlier ones that were sent to GPT (git-ignored; into `problems/briefs/` once the owner approves the result). GPT pushed `gpt/shorts-find-judge-repair` (2026-12-27, sixteen questions, no error but the missing hints); merged locally into `claude/new-formats`; finished the same day with hints, review and second reader (`data/drafts/shorts-gpt-4/`): **fifteen stay**, one could be answered without its skill; they wait for the owner to try them. For the next batch: a question on broadcasting that asks what one changed row, column or entry of a distance table shows (sketch in `review-report.md` there), and more for `image-gradients`, which has one. A question answered on a figure (`Handles`) would be a new kind in `judge/shorts.py`: not built.

**Read again for one thing** (the owner, 2026-12-28): does the text say what the question is about, and what each name in it holds? The 84 questions with code by the orchestrator (five rewritten), the 209 without by a fresh reader who saw neither skill nor key (nineteen rewritten, and one word in a twentieth): all their answers were right, so a blind score does not find this fault. Fourteen of the nineteen were GPT's, five from Opus 5.5. The check stands in both reviewers' prompts now. `data/drafts/shorts-names/`.

**Models** in Codex follow the Codex assignments in `problems/briefs/README.md`. In Claude Code (the owner, 2026-12-23): author and summaries Opus 5.6, high; who answers first and writes the hints Sonnet 5.6, high; reviewer and second reader Opus 5.6, xhigh. One agent, one job, one after the other. The page names only the model that wrote a question.

**What was learnt**
- A fault the owner finds in a question becomes a check in both reviewers' prompts, not a rule in `shorts/README.md` (the owner, 2026-12-28).
- A question may use only concepts its reader has met for certain; any other is left out, or explained where it stands. Blind readers who know everything do not notice such a word; one told to read as somebody who solved one problem and nothing else does.
- GPT-6.2 Sol: no wrong key in three batches. Weak: options that give the key away by their pattern, questions that do not need their skill, a thing named but never introduced (a matrix $M$, a slice, a label map).
- The new kinds (find where it breaks, judge a claim, the next step, one change) are good and hold in `choice`; their own weakness is a rule the key rests on that the question does not say (strictly above, which magnitude, what a limit forbids), found in five of sixteen.
- A second reader pays: after a review and its patch, it still found one question answerable from its own text and one with an unnamed matrix.
- Widgets look right at rest; faults come after two or three presses, at the end of a slider, or with a finger. `disabled` drops the focus.
- A `check` that measures what each option says catches a swapped key; one that tests a fixed list does not.
- An AC weeks ago does not mean the idea stuck.

**Tools** (dev machine): `problems/briefs/tools/` (`short-sheet.py`, `short-pictures.py`, `walk-shorts.mjs`, `cdp.mjs`); `data/drafts/shorts-gpt-3/` the last prompts as sent; `data/drafts/stats/` the mockups of F-013. A batch written beside other work gets a worktree and a dev server of its own (`LUNABITAT_WORKER=off`, port 5174, `web/.env` and `.venv` linked).
