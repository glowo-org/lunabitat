---
title: Two Stretches at Right Angles
subject: linalg
rating: 1300
tags: [linear-algebra, features, motion]
similar: [directions-that-stay, harris-response, lucas-kanade, rows-and-transposes, damped-and-weighted]
skills: [spectral-theorem, eigenvalues-and-eigenvectors]
assumes: [eigenvalues-and-eigenvectors]
gist: "A symmetric matrix taken apart by hand, on the structure tensor of a three-pixel window: its eigenvalues and unit eigenvectors, the two layers that add up to it, the third eigenvector of a 3x3 video tensor from the two that are given, with the flow it holds, the Shi–Tomasi scores of an edge and a corner, and the Harris response of one of the two."
composer: Fable 5.2
reviewer: Opus 5.6
---
Look at three small windows of an image. A tracker wants to follow each of them into the next frame of a video.

![Three windows of three pixels each. A pixel is shaded the way its brightness grows, and the arrow on it is its gradient. Under each window is its structure tensor $M$.](figure:three_windows)

Only the corner can be followed. The flat window has nothing to hold on to, and the edge looks the same after it has slid along itself. So a tracker first asks of every window: flat, edge or corner?

It has the **gradients** of the pixels: $(I_x, I_y)$ says how fast the brightness of a pixel grows to the right, and downwards. It gathers them into the [structure tensor](concept:structure-tensor) $M = G^\top G$ of the window, where the table $G$ has one gradient per row. The answer is in the four numbers of $M$, but they do not show it. Small numbers everywhere mean a flat window. But what in the other two says edge, and what says corner?

$M$ is **symmetric**: it equals its own transpose. A symmetric matrix is a very simple map. It stretches the plane along two directions that stand at a right angle, each by its own factor, and it does nothing else. The goal of this problem is to take a symmetric matrix apart into such stretches by hand, and to read from the factors what a structure tensor says about its window.

The directions that a map only stretches are its eigenvectors, and the factors are its eigenvalues. You should already know how to find the [eigenvalues and eigenvectors](concept:eigenvalues-and-eigenvectors) of a matrix with two rows, as in *Directions That Stay*. You type numbers, vectors and matrices into a form, and every attempt gets other windows.

These conventions hold for the whole problem:

- Vectors are columns. In an image, $x$ goes to the right and $y$ **down**; in a video, $t$ counts the frames.
- A **unit vector** has the length 1. Its entries often hold a square root: type $\frac{4}{\sqrt{17}}$ as `4/sqrt(17)`, and a fraction as `7/3`.
