---
title: The whole photo
kind: answer
fields: [limit]
tolerance: 0.00001
label_limit: "The score is ${{ show.z0 }}$, and the table says how many pixels have which slope. Every pixel may get lighter or darker by at most $\varepsilon$. The smallest $\varepsilon$ with which the score can reach 0, by the slopes. A decimal must be right to five decimal places"
figure_limit: slope_map
---
Now all $32 \cdot 32 = 1024$ pixels of your photo may change. Nobody should see it, so there is a limit $\varepsilon$ (epsilon): each pixel may get lighter or darker by at most $\varepsilon$. The length of the push does not matter any more, only this limit.

Every pixel has a slope. The table says how many pixels have which one, and your two pixels are among them:

![Left: the slopes of all pixels as colours, with your two pixels in frames. Teal: the score rises when the pixel gets lighter. Red: it falls. Right: how many pixels have which slope.](figure:slope_map)

Every slope stays as the table says, however the greys change. The score of your photo is ${{ show.z0 }}$, and the network changes its answer at 0. With a small limit, the score can move only a little. With a larger one, it can move further.

## What to submit

The smallest limit $\varepsilon$ with which the score can reach 0, by the slopes. You can type a calculation instead of its result. A decimal must be right to five decimal places.

<!-- hints -->
Try $\varepsilon = 0.001$: how much can the score move, at most?

<!-- hint -->
How should a teal pixel change to help most? And a red one?
<!-- /hints -->
