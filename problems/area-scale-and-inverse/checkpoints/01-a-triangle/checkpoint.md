---
title: A warp and a triangle
kind: answer
fields: [det, area]
label_det: "The determinant of $A = {{ warp.A | tex }}$"
label_area: "The signed area of the triangle $AP$, $AQ$, $AR$, its vertices taken in this order, for $P = ({{ warp.P | join(', ') }})$, $Q = ({{ warp.Q | join(', ') }})$ and $R = ({{ warp.R | join(', ') }})$: positive if the three image points run counter-clockwise on squared paper ($y$ up), negative if they run clockwise"
---
A warp moves every point of a picture. What was small may come out large, and what read from left to right may come out mirrored. For a map that a matrix performs, one number says how much larger, and whether mirrored.

## What a matrix does to an area

Take a matrix with two rows and two columns:

$$
A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}
$$

*Where the Basis Lands* read its columns as the places where $e_1 = (1, 0)$ and $e_2 = (0, 1)$ land. The unit square has $e_1$ and $e_2$ as two of its sides. So $A$ sends it to the parallelogram that has the two columns, $(a, c)$ and $(b, d)$, as two of its sides.

*Normals, Areas and Lines Through Points* measured such a parallelogram with the cross product of the plane, $u \times v = u_x v_y - u_y v_x$. Its size is the area of the parallelogram on $u$ and $v$. On squared paper, with $x$ to the right and $y$ up, it is positive when the turn from $u$ to $v$ is counter-clockwise, and negative when it is clockwise. Take the two columns of $A$ for $u$ and $v$, the first column first:

$$
\det A = a\,d - b\,c
$$

This number is the **determinant** of $A$. The unit square has the area 1, and the determinant is the area of what $A$ makes of it, with a sign.

## Every shape, not only the unit square

A map performed by a matrix treats every part of the plane alike: it keeps the lines of the grid straight, parallel and evenly spaced. So every square of the grid, wherever it lies and however small it is, comes out as a copy of that one parallelogram, scaled to its size. A shape is a sum of small squares. Hence, for every shape,

$$
\text{signed area of the image} = \det A \cdot \text{signed area of the shape}
$$

The determinant is the **factor by which the map multiplies areas**.

Its sign says whether the map turns the plane over. With a positive determinant, what ran counter-clockwise before the map still does after it. With a negative one it runs clockwise afterwards, as in a mirror.

## Example

$$
\det \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix} = 3 \cdot 2 - 1 \cdot 1 = 5
$$

This matrix sends the unit square to the parallelogram on $(3, 1)$ and $(1, 2)$, which has the area 5 and is not turned over. It makes every area five times as large.

## The signed area of a triangle

As in *Normals, Areas and Lines Through Points*, the signed area of the triangle with the vertices $X$, $Y$, $Z$, taken in this order, is half the cross product of the two edges that leave $X$:

$$
\tfrac{1}{2}\,(Y - X) \times (Z - X)
$$

On squared paper, with $y$ up, it is positive when $X$, $Y$, $Z$ run counter-clockwise and negative when they run clockwise.

## Task

A warp has the matrix

$$
A = {{ warp.A | tex }}
$$

On a sheet of squared paper, with $x$ to the right and $y$ **up**, a triangle has the vertices

$$
P = ({{ warp.P | join(", ") }}) \qquad Q = ({{ warp.Q | join(", ") }}) \qquad R = ({{ warp.R | join(", ") }})
$$

The warp sends them to $AP$, $AQ$ and $AR$, the vertices of another triangle.

## What to submit

- The determinant of $A$.
- The signed area of the triangle $AP$, $AQ$, $AR$, with its vertices in this order. The sign counts.
