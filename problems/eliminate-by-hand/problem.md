---
title: Three Matches, One Affine Map
subject: linalg
rating: 1000
tags: [linear-algebra, geometry]
similar: [warp-affine, homography-dlt]
skills: [elimination]
gist: "Gaussian elimination by hand on the 3x3 system of an affine map through three point matches: the multipliers and the matrix after the first step, the upper-triangular U and its pivots, one row of the map by back substitution, then L and the other row by two triangular solves."
composer: Fable 5.2
reviewer: Opus 5.5
---
Drag three corners of a picture in an image editor, and the whole picture follows. It shifts, turns, stretches and slants until the three corners sit where you put them.

![Left: a picture with three corners marked. Right: the three corners are dragged to new places, and every other point of the picture follows. Straight lines stay straight, and parallel lines stay parallel.](figure:drag_corners)

OpenCV does this with `cv2.getAffineTransform`: three point matches go in, a map of the whole plane comes out. A panorama stitcher lines up one photo with the next in a similar way, with a map of a few more numbers.

Between the matches and the map there is a system of linear equations. In this problem you solve it the way every library does underneath: by **elimination**. It is the first problem of the block on linear systems. You need a matrix times a vector (*Where the Basis Lands*) and the product of two matrices (*Points as Rows*).

## The map

An **affine map** of the plane is a linear map followed by a shift. It sends the point $(x, y)$ to the point $(x', y')$ with

$$
x' = a\,x + b\,y + c \qquad y' = d\,x + e\,y + f
$$

Six numbers fix it. Code keeps them in a matrix with two rows and three columns: $(a, b, c)$ is called the first row of the map, and $(d, e, f)$ the second.

A **match** is a point together with the place where it has to land. Each attempt gives you three matches with small whole coordinates, and you find the six numbers of the map that does all three.

You do everything by hand and type numbers and matrices into a form; every attempt gets new matches. The numbers are whole, or fractions with small denominators: keep fractions as fractions. Later answers build on earlier ones, so keep your working. Pencil and paper are enough.
