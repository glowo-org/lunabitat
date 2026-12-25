---
title: Lines That Almost Meet
subject: linalg
rating: 1400
tags: [linear-algebra, geometry, least-squares]
similar: [turn-stretch-turn, count-the-solutions, best-fit-by-hand, homography-dlt, fundamental-matrix, ransac-line]
skills: [homogeneous-least-squares]
gist: "Homogeneous least squares by hand: the line with the smallest sum of squared distances from four noisy edge points, the best common point of four lines that almost meet as the unit vector with the smallest |Ap|, and why fixing the last entry to 1 gives another pixel and cannot give a point at infinity."
composer: Fable 5.2
reviewer: Opus 5.6
---
Lane markings run side by side on a straight road. In the image of a camera in the car they run together in one pixel, their **vanishing point**. Write that pixel as $p = (x, y, 1)$ and each marking as a row $(a, b, c)$ of a matrix $A$. For exact lines, the pixel is the answer of $Ap = 0$, as in *None, One or a Line of Them*.

A real line detector is not exact: every line it finds is a little off. So four markings of one road almost meet, and no pixel is on all four.

![Left: four lane markings from a detector. They seem to meet in one point. Right: the gray square, drawn larger. The lines cross in six places, and no point is on all four.](figure:almost_meet)

Now $Ap = 0$ has one answer only, $p = 0$, and that is no pixel. So ask for less: the $p$ that brings $Ap$ closest to zero. But halve $p$, and $Ap$ is halved too, so $p = 0$ wins again. The length of $p$ says nothing about the pixel, because $(x, y, 1)$ and $(2x, 2y, 2)$ are the same one. So fix the length to 1.

The goal of this problem is to find, by hand, the $p$ of length 1 that brings $Ap$ closest to zero when no pixel makes it zero. Measured numbers are never exact, so vision meets this question again and again. Programs that compute a homography or a fundamental matrix from noisy matches answer it with one call of `np.linalg.svd`, which shows nothing of how.

You need the [singular value decomposition](concept:svd) of a small matrix, as in *Turn, Stretch, Turn*, the unit [eigenvectors of a symmetric matrix](concept:spectral-theorem), as in *Two Stretches at Right Angles*, and pixels and lines in [homogeneous coordinates](concept:homogeneous-coordinates). You type numbers, vectors and matrices into a form, and every attempt gets other numbers.

These conventions hold for the whole problem:

- Vectors are columns, written $(x, y)$ inside a sentence. $x$ goes to the right and $y$ **down**, as in an image. The coordinates are small, for work by hand, and may be negative.
- The line $(a, b, c)$ holds the pixels with $ax + by + c = 0$.
- A **unit vector** has the length 1. Type $\frac{2}{\sqrt{31}}$ as `2/sqrt(31)`. A decimal passes too, if it is right to four decimal places.
