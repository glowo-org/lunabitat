---
title: A step that bends
kind: answer
fields: [adds, miss2]
label_adds: "What the last term of the parabola, $a\,h^2$, adds to the grey value for your step, with its sign"
label_miss2: "What is still missing at $t = {{ t1 }}$: the grey value on the curve minus the one on the parabola, with its sign"
---
This is the pixel of checkpoint 1, with $x(t) = {{ show.curve }}$. For the step along the line, from $t = {{ t0 }}$ to $t = {{ t1 }}$, the miss was ${{ show.miss }}$.

The line misses because the slope of the curve is not the same everywhere. It changes with $t$, so the slope has a slope of its own:

![Left: your curve. Right: its slope at every noise level. That is a curve again. The orange point is the slope that the line used.](figure:slope_everywhere)

The slope of the slope is called the **second derivative**, and it is written $x''(t)$. It says how much the slope changes for each 1 that $t$ grows.

A line has the same slope everywhere. A parabola does not, so it can do better. Write $h$ for the step, the change of $t$ from ${{ t0 }}$. The parabola is the line with one more term:

$$
x({{ t0 }}) + x'({{ t0 }}) \cdot h + a\,h^2
$$

The number $a$ is chosen so that at $t = {{ t0 }}$ the parabola agrees with the curve in three things: the value, the slope, and the slope of the slope.

## What to submit

- What the last term, $a\,h^2$, adds to the grey value for your step to $t = {{ t1 }}$.
- What is still missing then: the grey value on the curve at $t = {{ t1 }}$, minus the one on the parabola.

Give both with their signs. Do not round: both are short decimals. The second derivative is a small number: keep it as a fraction, or with all its digits.

<!-- hints -->
The slope of the slope of $a\,h^2$ alone?

<!-- hint -->
For $x''$: the slope at any $t$, as a formula?
<!-- /hints -->
