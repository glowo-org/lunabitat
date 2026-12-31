---
id: IS-006
kind: issue
title: Earlier Shorts answers can be shown beside a later revision
summary: Submissions resolves a question by name and variant index in the current bank. A changed key can hide the original answer, and unchanged option indices can silently refer to different options.
level: tech
area: problems
status: open
severity: medium
links: [F-012, M-009, W-017]
updated: 2026-12-30
---
`web/src/lib/server/shorts.ts` stores the question ID, kind, variant index, answer, verdict and skills in `short_answers`. Both recentShorts and reviewShort read text from the current bank. The changed flag compares the verdict alone. For example, replacing a distractor can make an old wrong choice appear to be a different wrong choice. A shorter variant list can also leave an old answer without a question.

Before publishing major edits, propose saving question revisions for review, or explicitly marking a prior version as unavailable where it cannot be reconstructed. Preserve the recorded skills and verdicts. D-034 does not authorize a migration or recalculation of past answers.
