---
id: IS-005
kind: issue
title: Some existing See why examples disagree with their exercises
summary: Check finite pyramid sizes and borders, rounded resize coordinates, window sums and the Sobel caption before changing existing explanations.
level: tech
status: open
area: problems
severity: medium
links: [F-012, F-014, W-017]
updated: 2026-12-30
---
The first review of the Codex batch found these in material that predates the batch. Owner approved the corrections and independent review on 2026-12-30.

- `shorts/image-pyramids/_summary.py` states an exact geometric-series total for a finite pyramid. Use an approximation under explicit size and rounding assumptions. `web/src/lib/widgets/Halving.svelte` extends the stripe pattern beyond the displayed image. Match the reflected boundary of `gaussian-pyramid` at each reduction.
- `web/src/lib/widgets/Resize.svelte` marks rounded coordinates as exact. Check ties and both dimensions. Keep the bilinear material used by other questions in `shorts/interpolation/_summary.py`.
- `shorts/local-statistics/_summary.py` omits the second image's own sum in the covariance example. Retain the general formula and make the window height assumption explicit.
- In `concepts/image-gradients.py` the dashed line on a smooth ramp denotes constant brightness. The current label implies an edge.

Evidence and proposed edits in `data/drafts/shorts-codex-1/review/findings.md` and `review.diff`. Use only the relevant changes and preserve the coverage of the other exercises.
