---
title: What a Fit Can Reach
subject: linalg
rating: 1300
tags: [linear-algebra, geometry, least-squares]
similar: [best-fit-by-hand, split-along-a-line, straighten-a-frame, ncc-matching, ransac-line, laplacian-sharpness]
skills: [orthogonal-projection, qr-least-squares]
gist: "A least-squares fit as a projection, by hand: the matrix that projects a three-pixel patch onto one pattern and what it leaves, the projection onto the plane of two patterns with the fitted patch and the leftover, the same fit through Gram-Schmidt's Q and R (R w = Q^T b), and the leverages of four edge points with what a slip of the far one does to the fitted line."
composer: Fable 5.2
reviewer: Opus 5.5
---
A matcher compares a patch of one photo with a patch of another. First it takes out of each patch what should not count. The best-known step is to subtract the mean, so that a patch which is only brighter overall still matches. *Template Matching by ZNCC* starts like this.

That step is a fit. In *The Line Nobody Is On* the mean was the one number closest to all the pixels, and the subtraction keeps the leftover. The glow of a lamp at the side can be fitted and taken out in the same way. But a matcher has thousands of patches. Does each one need a fit of its own?

![A fit with two columns, $a_1$ and $a_2$, drawn in space. Their mixes fill the gray plane. The measurements $b$ lie outside it. $p$ is the point of the plane nearest to $b$, and $e$ is the leftover.](figure:reach)

Look at where the fitted values can be. They are $A\,w$, a mix of the columns of $A$, so they stay in the plane of the columns, whatever the unknowns $w$ are. That plane is all the fit can **reach**. The measurements $b$ are almost never in it, so least squares takes the nearest point: their shadow $p$ on the plane.

The goal of this problem is to cast that shadow with one matrix, the same for every $b$:

$$
p = P\,b
$$

$P$ is made of the columns alone. So you have it, and can read from it what the fit will do, before anything is measured.

You need [least squares and the normal equations](concept:least-squares) from *The Line Nobody Is On*, the [projection onto a direction](concept:vector-projection) from *Along the Line and Away from It*, the [inverse of a $2 \times 2$ matrix](concept:matrix-inverse) from *Undoing a Warp*, and [Gram–Schmidt with its triangular factor](concept:gram-schmidt) from *Six Numbers, One Rotation*.

A **patch** is three pixels in a row, written as a vector with the left pixel on top, so you can draw it as an arrow in space. A **leftover** is the measured value minus the fitted one, in that order. Vectors are columns.

You work with pencil and paper and type your answers into a form, and every attempt gets other numbers. Every answer is a whole number or a fraction. Type a fraction as a fraction, such as `-5/16`; a sum such as `1/3 + 1/14` works too.
