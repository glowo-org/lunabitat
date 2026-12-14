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
Drag three corners of a picture in an image editor and the whole picture follows: it shifts, turns, stretches and slants until the three points sit where you put them. A panorama stitcher lines one photo up with the next in much the same way, with a map of a few more numbers, and OpenCV has a function for it, `cv2.getAffineTransform`: three point matches go in, a map of the whole plane comes out.

Between the matches and the map stands a system of linear equations. This problem solves it as every library does underneath, by **elimination**. It is the first problem of the block on linear systems. It builds on *Where the Basis Lands* (a matrix times a vector) and on *Points as Rows* (the product of two matrices), and everything is done by hand.

## The map

An **affine map** of the plane is a linear map followed by a shift. It sends the point $(x, y)$ to the point $(x', y')$ with

$$
x' = a\,x + b\,y + c \qquad y' = d\,x + e\,y + f
$$

Six numbers fix it. Code keeps them in a matrix with two rows and three columns, so $(a, b, c)$ is called the first row of the map and $(d, e, f)$ the second.

A **match** is a point together with the place where it has to land. Each attempt hands you three matches with small whole coordinates, and you find the six numbers of the map that performs all three.

## Checkpoints

There are four. Each asks for a few numbers and matrices, which you type into a form, and every attempt draws other matches.

1. **Checkpoint 1**: the matches as a system of equations, and the first step of elimination.
2. **Checkpoint 2**: the rest of the elimination.
3. **Checkpoint 3**: the first row of the map.
4. **Checkpoint 4**: the second row of the map, from what is already on your paper.

A checkpoint opens once the one before it is accepted, and each one goes on where the last one stopped, so keep your working. After each, a short page looks back at what your numbers mean, and the last one shows what libraries do with the same idea.

The numbers are whole or fractions with small denominators. Keep the fractions as fractions. Pencil and paper are enough.
