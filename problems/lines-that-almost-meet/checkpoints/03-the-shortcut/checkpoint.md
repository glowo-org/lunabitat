---
title: The shortcut that fails
kind: answer
fields: [vp_fixed, p_far]
up_to_p_far: sign
label_vp_fixed: "The pixel $(x, y)$ that makes $\lVert A\,(x, y, 1) \rVert$ smallest, for $A = {{ A | tex }}$: $x$ in the top box, $y$ in the bottom box"
label_p_far: "The unit vector $p$ that makes $\lVert Bp \rVert$ smallest, for $B = {{ B | tex }}$: three entries from top to bottom. Type a root as `2/sqrt(31)`"
---
A pixel is $(x, y, 1)$. So you could write the 1 into the unknown from the start. Then only $x$ and $y$ are unknown, and each line gives one ordinary equation:

$$
a_i\,x + b_i\,y = -c_i
$$

Four equations for two unknowns: that is the [least squares](concept:least-squares) of *The Line Nobody Is On*. It needs no eigenvalue, and no unit vector. Many programs take this shortcut.

## Your four lines again

$$
A = {{ A | tex }}, \qquad G = A^\top A = {{ a_G | tex }}
$$

With the unit vector you found the pixel ${{ a_vp_tex }}$. Now find the pixel of the shortcut: the $(x, y)$ that makes $\lVert A\,(x, y, 1) \rVert$ smallest.

## Four other lines

A second camera hangs from a bridge and looks straight down on the same road. Its detector reports these four markings:

$$
\begin{aligned} l_1 &: \quad {{ b_eqs[0] }} \\ l_2 &: \quad {{ b_eqs[1] }} \\ l_3 &: \quad {{ b_eqs[2] }} \\ l_4 &: \quad {{ b_eqs[3] }} \end{aligned}
$$

![The four lines of the second camera in its image, $y$ down.](figure:far_lines)

Their matrix is $B$. The product $B^\top B$ is worked out for you, and its smallest eigenvalue is ${{ b_lam }}$:

$$
B = {{ B | tex }}, \qquad B^\top B = {{ b_H | tex }}
$$

## Task

1. For $A$: find the pixel $(x, y)$ that makes $\lVert A\,(x, y, 1) \rVert$ smallest, by ordinary least squares.
2. For $B$: find the unit vector $p$ that makes $\lVert Bp \rVert$ smallest, as you did for $A$ in checkpoint 2.

## What to submit

- The pixel of the shortcut for $A$: $x$ in the top box, $y$ in the bottom box. Type a fraction as a fraction, such as `9/7`.
- The unit vector for $B$: three entries from top to bottom. Either sign passes. Type an entry with a square root as it is, for example `2/sqrt(31)`.

<!-- hints -->
For $B$: keep all three entries of $p$ unknown.

<!-- hint -->
In your system, the first two rows are not enough.
<!-- /hints -->
