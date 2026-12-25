---
title: Three Matches, One Affine Map
subject: linalg
rating: 1000
tags: [linear-algebra, geometry]
similar: [warp-affine, homography-dlt]
skills: [gaussian-elimination]
gist: "Gaussian elimination by hand on the 3x3 system of an affine map through three point matches: the multipliers and the matrix after the first step, the upper-triangular U and its pivots, one row of the map by back substitution, then L and the other row by two triangular solves."
composer: Fable 5.2
reviewer: Opus 5.5
---
Drag three corners of a picture in an image editor, and the whole picture follows. It shifts, turns, stretches and slants until the three corners sit where you put them.

![Left: a picture with three corners marked. Right: the corners are dragged to new places, and every other point follows. Straight lines stay straight, and parallel lines stay parallel.](figure:drag_corners)

OpenCV does this with `cv2.getAffineTransform`: three point matches go in, a map of the whole plane comes out. Between the two there is a system of linear equations. Each equation holds several unknowns, so none of them can be read from it directly.

**Elimination** takes the unknowns out of the equations, one after the other, until one stands alone. The goal of this problem is to do this by hand, as libraries do it, and to keep the part of the work that can be used again: a second system with the same three points then costs far less.

You need a [matrix times a vector](concept:matrix-vector-product) (*Where the Basis Lands*) and the [product of two matrices](concept:matrix-multiplication) (*Points as Rows*).

## The map

An **affine map** of the plane is a linear map followed by a shift. It sends the point $(x, y)$ to the point $(x', y')$ with

$$
x' = a\,x + b\,y + c \qquad y' = d\,x + e\,y + f
$$

Code keeps the six numbers in a matrix with two rows and three columns: the linear part, then the shift in the last column. So $(a, b, c)$ is called the first row of the map, and $(d, e, f)$ the second.

A **match** is a point together with the place where it has to land. Each attempt gives you three new matches. The numbers are whole, or fractions with small denominators: keep fractions as fractions. Later answers build on earlier ones, so keep your working.
