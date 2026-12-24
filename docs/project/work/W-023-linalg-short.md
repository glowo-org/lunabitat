---
id: W-023
kind: work
title: The linear-algebra problems finished (D-022, F-014, F-015)
summary: All 25 linear-algebra problems are short, in both languages, with concepts linked and hints where one goes astray; on the branch claude/linalg-rest, PR 62, which waits for the owner to merge it.
level: tech
status: blocked
links: [D-022, F-010, F-014, F-015, W-021, W-026]
updated: 2026-12-25
---
Job 1 of W-026. **Waits for the owner**: to merge PR 62 (`claude/linalg-rest`, opened 2026-12-25 on their word), and the rating of `response-curve-fit` (1500 as picked; 1400 proposed).

**Done** (2026-12-24 and 25), 22 problems after the three models (`split-along-a-line`, `rows-and-transposes`, `rotate-about-centre`): shortened by one agent each (Opus, high), reviewed in seven batches (Opus, xhigh, one at a time), corrected and translated by the writers, hints by Sonnet (high), reviewed again. The 20 with steps went from 87,000 to 48,500 words of English. The four that were not on `main` (`orthogonality-gate`, `damped-and-weighted`, `response-curve-fit`, `least-squares-gate`) are in git here; the branch `claude/linalg-last-four` holds their old form only.
- **Eight new concepts**: `unit-circle`, `cross-product`, `elimination`, `matrix-inverse`, `basis`, `rank-nullspace`, `orthogonal-matrix`, `gram-schmidt`; `least-squares` states the normal equations.
- **A gate** has no hints, and no concept links on its overview and briefs (the owner). The five read as one series; the owner says what they think when they take one.
- **On the site**: a formula keeps its punctuation, Vietnamese words in a formula keep their letters whole, the names of a widget's arrows stand on their outer sides.
- **One Vietnamese word for one thing**: xanh dương / xanh lá, cặp điểm khớp, phép dịch (shift), phép tịnh tiến (translation), phép dời hình (rigid motion), ảnh ra, thừa số, quy trình Gram–Schmidt. `data/drafts/tools/terms.py` counts them.

**What the reviews taught** (to put into the briefs, with the owner's yes):
- 3D figures were seen from behind in four problems, which shows a left-hand rule: check the side with numbers.
- Writers cut the briefs too far, the method with them: two thirds is the aim, and a step nobody can start is worse than one sentence too many.
- In every batch of hints one or two failed in the same two ways: the honest answer leads to a wrong result or a longer road, or the hint says what `after.md` says.

**After the merge**: the agents' notes are in `data/drafts/linalg-batch-<n>/`; delete the branch `claude/linalg-last-four`; `proof-sheet.mjs` should wait for the fonts and use one browser for all pages (asked for five times).
