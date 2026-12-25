---
title: The Nearest Thing to an Inverse
subject: linalg
rating: 1400
tags: [linear-algebra, geometry, least-squares, camera]
similar: [turn-stretch-turn, damped-and-weighted, best-fit-by-hand, count-the-solutions, area-scale-and-inverse]
skills: [pseudo-inverse, svd]
assumes: [svd]
gist: "The pseudo-inverse by hand, on cameras far away that each give one number for a point: (A^T A)^-1 A^T and the least-squares point of three cameras, P^T (P P^T)^-1 and the point nearest to the origin for one camera in space, V Sigma+ U^T for three cameras that look the same way, and what a singular value of 1/10 does to an error in the readings, with and without the cut."
composer: Fable 5.2
reviewer: Opus 5.6
---
A point stands somewhere in a scene, and a few cameras look at it from far away. Each camera reports where it sees the point, and from these reports you want the point itself. Vision calls this triangulation.

Look at the scene from above. A camera far away draws it on a line, as the drawing of *Where the Basis Lands* drew space on paper: with a matrix, here of one row, $a$. So it gives one number for the point $X = (x, y)$, its **reading**:

$$
b = a \cdot X = a_1 x + a_2 y
$$

![A camera far away, to the lower right, with $a = (2, 1)$. It carries every point along a dashed line onto its image line, and reads a number there. The points $(1, 1)$ and $(0, 3)$ lie on one dashed line: both read 3.](figure:one_camera)

All the points with one reading lie on one line, at a right angle to $a$: a **line of sight**. Along it the camera cannot tell one point from another.

Put one camera into each row of a matrix $A$, and the readings into a vector $b$: the reports say $AX = b$. With two cameras that look in different directions, $A$ has an inverse, and the point is $A^{-1} b$. But cameras rarely come like that.

A third camera gives a third equation, and with a little noise no point fits all three. A single camera gives too few equations, and a whole line of points fits. Either way $A$ is not square, and it has no inverse.

The goal of this problem is to build, by hand, the matrix that takes the place of the inverse where there is none: the **pseudo-inverse** $A^+$. It is made from the cameras alone, and for every $b$ it gives one point, $A^+ b$. You will know which point that is, and why this one, whether the equations are too many or too few.

You need the [inverse of a matrix with two rows](concept:matrix-inverse) from *Undoing a Warp*, [least squares and the normal equations](concept:least-squares) from *The Line Nobody Is On*, and the [singular value decomposition](concept:svd) from *Turn, Stretch, Turn*.

These conventions hold for the whole problem:

- Vectors are columns, written $(x, y)$ inside a sentence. $x$ goes to the right and $y$ up, in the scene and in an image.
- You work by hand and type your answers into a form; every attempt gets other cameras. Type a fraction as `7/11` and a decimal as `0.35`.
