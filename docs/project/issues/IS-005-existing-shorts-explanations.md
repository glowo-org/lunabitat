---
id: IS-005
kind: issue
title: Some existing See why examples disagree with their exercises
summary: Corrected the four existing explanations and both widgets, including reflection for small dimensions.
level: tech
status: resolved
area: problems
severity: medium
links: [F-012, F-014, W-017]
updated: 2026-12-31
---
The first review of the Codex batch found these in material that predates the batch. Owner approved the corrections and independent review on 2026-12-30.

- `shorts/image-pyramids/_summary.py` states an exact geometric-series total for a finite pyramid. Use an approximation under explicit size and rounding assumptions. `web/src/lib/widgets/Halving.svelte` extends the stripe pattern beyond the displayed image. Match the reflected boundary of `gaussian-pyramid` at each reduction.
- `web/src/lib/widgets/Resize.svelte` marks rounded coordinates as exact. Check ties and both dimensions. Keep the bilinear material used by other questions in `shorts/interpolation/_summary.py`.
- `shorts/local-statistics/_summary.py` omits the second image's own sum in the covariance example. Retain the general formula and make the window height assumption explicit.
- In `concepts/image-gradients.py` the dashed line on a smooth ramp denotes constant brightness. The current label implies an edge.

Evidence and proposed edits in `data/drafts/shorts-codex-1/review/findings.md` and `review.diff`. Use only the relevant changes and preserve the coverage of the other exercises.

Resolved 2026-12-31. The finite pyramid example now uses actual rounded dimensions and reflected samples. Removed the old fixed total. The resize readout distinguishes exact and rounded values. Checked the bilingual summaries and the two compiled widgets with mouse, touch and keyboard, all 144 resize pairs and 24 pyramid cases. Added regression tests for repeated reductions to a single pixel.
