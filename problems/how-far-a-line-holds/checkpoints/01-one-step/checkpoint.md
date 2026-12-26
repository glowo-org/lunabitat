---
title: One step along the line
kind: answer
fields: [line, miss]
label_line: "The grey value where the step lands, at $t = {{ t1 }}$"
label_miss: "The miss at $t = {{ t1 }}$: the grey value on the curve minus the one where the step lands, with its sign"
---
Here is your pixel. While the noise level $t$ falls, its grey value moves along the curve

$$
x(t) = {{ show.curve }}
$$

The noise level says how strong the noise still is. At $t = 0$ the picture is clean.

The sampler stands at $t = {{ t0 }}$. It knows the grey value and the slope there, and it goes straight on to $t = {{ t1 }}$: it moves along the tangent of the curve at $t = {{ t0 }}$.

![The curve of your pixel. The sampler starts at the orange point.](figure:your_curve)

A real sampler never sees the whole curve. Here you know it, so you can see by how much the step misses.

## What to submit

- The grey value where the step lands, at $t = {{ t1 }}$.
- The **miss**: the grey value that the curve has at $t = {{ t1 }}$, minus the one where the step lands. Give it with its sign.

Do not round to whole greys: both numbers are short decimals, and the form needs all of their digits.

<!-- hints -->
The change of $t$ in your step: which sign?
<!-- /hints -->
