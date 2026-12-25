---
title: Four lines, one point
kind: answer
fields: [G, vp, misses]
up_to_misses: sign
label_G: "$G = A^\top A$ for $A = {{ A | tex }}$, entry by entry as you would write it on paper"
label_vp: "The pixel $(x, y)$ of the unit vector $p$ that has the smallest $\lVert Ap \rVert$: $x$ in the top box, $y$ in the bottom box"
label_misses: "$Ap$ for that unit vector $p$: four numbers, for $l_1$ to $l_4$ from top to bottom. Type a root as `2/sqrt(31)`"
---
A line detector has run on one frame of a road camera, and it reports four lane markings:

$$
\begin{aligned} l_1 &: \quad {{ a_eqs[0] }} \\ l_2 &: \quad {{ a_eqs[1] }} \\ l_3 &: \quad {{ a_eqs[2] }} \\ l_4 &: \quad {{ a_eqs[3] }} \end{aligned}
$$

![Your four lines in the image, $y$ down.](figure:four_lines)

Stack the four lines as the rows of a matrix:

$$
A = {{ A | tex }}
$$

A pixel on all four lines, written as $p = (x, y, 1)$, would have $Ap = 0$. Your lines almost meet, but no pixel is on all four: $Ap = 0$ holds for $p = 0$ only.

So take the unit vector $p$ that makes $\lVert Ap \rVert$ smallest. It has three entries, and it stands for a pixel in homogeneous coordinates: divide it by its last entry, and the first two entries are $x$ and $y$.

The matrix $G = A^\top A$ has three rows, so its eigenvalues are the roots of a cubic, and you need not solve one. The smallest eigenvalue of your $G$ is ${{ a_lam }}$.

## Task

1. Compute $G = A^\top A$.
2. Find the unit vector $p$ that makes $\lVert Ap \rVert$ smallest, and the pixel that it stands for.
3. Compute the four numbers of $Ap$ for that unit vector: by how much $p$ misses each equation.

## What to submit

- $G$: three rows of three boxes, entry by entry as you would write it on paper.
- The pixel: $x$ in the top box, $y$ in the bottom box. Type a fraction as a fraction, such as `9/7`.
- $Ap$ for the unit vector $p$: four numbers, for $l_1$ to $l_4$ from top to bottom. Type an entry with a square root as it is, for example `2/sqrt(31)`. Either sign passes, because $p$ and $-p$ stand for the same pixel.

<!-- hints -->
For the noisy points, what was $n$ to $D^\top D$?

<!-- hint -->
With the eigenvalue known, which linear system gives $p$?
<!-- /hints -->
