---
title: The best separable filter
kind: answer
fields: [K1, err]
label_K1: "$K_1$: the kernel of one layer that is closest to $K = {{ kernel.K | tex }}$ in the Frobenius norm, entry by entry"
label_err: "$\lVert K - K_1 \rVert_F$: the distance from $K$ to $K_1$, one number"
---
A [filter](concept:cross-correlation) whose kernel is one layer, $K = c\,r^\top$, is **separable**. It runs as two passes: every row of the image is filtered with $r^\top$, then every column of the result with $c$. For a kernel of 3 by 3 that is 6 multiplications for a pixel, not 9. For the 15 by 15 kernel of a blur, as in *Separable Gaussian Blur*, it is 30, not 225.

Your kernel is not one layer:

$$
K = {{ kernel.K | tex }}
$$

![Your kernel. A light cell is a positive weight, a darker cell is a negative one, and a cell in between is 0.](figure:your_kernel)

So no two such passes do exactly what it does. But a separable kernel can stand in for it: the kernel of one layer that is closest to $K$.

$K$ is symmetric, so its eigenvectors stand at right angles to each other. Two of them are given to you, in whole numbers and not of length 1:

$$
a = {{ kernel.a | tex }} \qquad b = {{ kernel.b | tex }}
$$

The third eigenvalue of $K$ is 0.

## What to submit

- $K_1$: the kernel of one layer that is closest to $K$ in the Frobenius norm. Three rows of three entries, each a whole number or a fraction.
- $\lVert K - K_1 \rVert_F$: the distance from your kernel to $K_1$, the root of the sum of the nine squared differences.

<!-- hints -->
Which layers of $K$ do $a$ and $b$ give?

<!-- hint -->
Drop one layer: how far from $K$ are you then?
<!-- /hints -->
