---
title: How Much an Error Grows
subject: linalg
rating: 1400
tags: [linear-algebra, geometry, camera, svd]
similar: [nearest-thing-to-an-inverse, turn-stretch-turn, response-curve-fit, homography-dlt, damped-and-weighted, lu-partial-pivoting]
skills: [condition-number]
gist: "The condition number by hand: the relative error of the readings of two cameras and that of their point, against sigma_1 / sigma_2, and its square for A^T A; cameras of zoom 1 at a wide and at a narrow angle, and how far one wrong reading moves their point; the matrix of a line fit in raw pixel coordinates, centred, and normalised until kappa is 1."
composer: Fable 5.2
reviewer: Opus 5.6
---
Two cameras look at a point from far away. Each one gives you a number, and from the two numbers you compute where the point is. But no camera is exact.

Look at the scene from above, as *The Nearest Thing to an Inverse* did. A camera far away gives one number for the point $X = (x, y)$, its **reading**:

$$
b = a \cdot X = a_1 x + a_2 y
$$

All the points with one reading lie on one line, at a right angle to $a$: a **line of sight**. The length of $a$ is the zoom of the camera. Put one camera into each row of a matrix $A$, and the two readings into a vector $b$. Then $AX = b$, and the point is where the two lines of sight cross: $X = A^{-1} b$.

![Two pairs of cameras look at one point (black). Solid: the lines of sight of the exact readings. Dashed: those of the readings that came, each off by the same small amount in both pictures. Green: the point computed from them.](figure:same_error)

In both pictures every reading is off by the same small amount. On the left, the point you compute has hardly moved. On the right, it lies far from the true one. Only the matrix $A$ is different.

The goal of this problem is to tell from a matrix, before any reading comes in, how much a small error in what you measure can grow in what you compute. One number says it: the **condition number** of the matrix. With it you know which answers to trust, and how to write equations whose answers can be trusted. Vision needs this wherever it solves equations made from measurements: for a point from two views, a line through edge pixels, a homography from point matches.

You need the [singular values](concept:svd) of a matrix, as in *Turn, Stretch, Turn*, and the [inverse of a matrix with two rows](concept:matrix-inverse), as in *Undoing a Warp*.

These conventions hold for the whole problem:

- Vectors are columns, written $(x, y)$ inside a sentence. In the scene, $x$ goes to the right and $y$ up.
- $\lVert v \rVert$ is the length of the vector $v$.
- You work by hand and type your answers into a form; every attempt gets other numbers. Type a fraction as `5/11`, a decimal as `0.35` and a root as `sqrt(7)`.
