---
title: A warp and a triangle
kind: answer
fields: [det, area]
label_det: "The determinant of $A = {{ warp.A | tex }}$"
label_area: "The signed area of the triangle $AP$, $AQ$, $AR$, its corners taken in this order, for $P = ({{ warp.P | join(', ') }})$, $Q = ({{ warp.Q | join(', ') }})$ and $R = ({{ warp.R | join(', ') }})$: positive if the three image points run counter-clockwise on squared paper ($y$ up), negative if they run clockwise"
---
A warp can make things larger, and it can mirror them. For a map done by a matrix, one number tells you both: how much larger, and whether mirrored.

A matrix $A$ sends $e_1 = (1, 0)$ to its first column, and $e_2 = (0, 1)$ to its second column. So it turns the unit square into the parallelogram on its two columns. The signed area of that parallelogram, the cross product of the first column and the second, is the **determinant** of $A$:

$$
A = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \qquad \det A = (a, c) \times (b, d) = a\,d - b\,c
$$

![Left: the unit square. Middle: the parallelogram on $a_1 = (3, 1)$ and $a_2 = (1, 2)$, with $\det A = 3 \cdot 2 - 1 \cdot 1 = 5$. Right: the same two columns in the other order.](figure:square_to_parallelogram)

The determinant is positive when the turn from the first column to the second is counter-clockwise ($y$ up), and negative when it is clockwise: then the map turns the plane over, as a mirror does.

A matrix treats every part of the plane alike. So the determinant is the **factor on every area**, not only on that of the unit square:

$$
\text{signed area of the image} = \det A \cdot \text{signed area of the shape}
$$

For a triangle $X$, $Y$, $Z$, with its corners taken in this order, the signed area is

$$
\tfrac{1}{2}\,(Y - X) \times (Z - X)
$$

It is positive when you go round $X$, $Y$, $Z$ counter-clockwise ($y$ up), and negative when you go round clockwise.

## Your warp

$$
A = {{ warp.A | tex }}
$$

On a sheet of squared paper, with $x$ to the right and $y$ **up**, a triangle has the corners

$$
P = ({{ warp.P | join(", ") }}) \qquad Q = ({{ warp.Q | join(", ") }}) \qquad R = ({{ warp.R | join(", ") }})
$$

![Left: your triangle, with arrows in the order $P$, $Q$, $R$. Right: the two columns of $A$.](figure:your_triangle)

The warp sends the corners to $AP$, $AQ$ and $AR$, the corners of another triangle.

## What to submit

- The determinant of $A$.
- The signed area of the triangle $AP$, $AQ$, $AR$, with its corners in this order. The sign counts.
