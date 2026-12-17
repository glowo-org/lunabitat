---
title: A warp and a triangle
kind: answer
fields: [det, area]
label_det: "The determinant of $A = {{ warp.A | tex }}$"
label_area: "The signed area of the triangle $AP$, $AQ$, $AR$, its corners taken in this order, for $P = ({{ warp.P | join(', ') }})$, $Q = ({{ warp.Q | join(', ') }})$ and $R = ({{ warp.R | join(', ') }})$: positive if the three image points run counter-clockwise on squared paper ($y$ up), negative if they run clockwise"
---
A warp moves every point of a picture. Small things may come out large, and writing may come out mirrored. For a map done by a matrix, one number tells you both: how much larger, and whether mirrored.

## What a matrix does to the unit square

Start with the unit square. Two of its sides are $e_1 = (1, 0)$ and $e_2 = (0, 1)$. Take a matrix

$$
A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}
$$

*Where the Basis Lands* showed that $A$ sends $e_1$ to its first column $(a, c)$, and $e_2$ to its second column $(b, d)$. So $A$ turns the unit square into the parallelogram on its two columns.

![Left: the unit square, with the area 1. Middle: the parallelogram on the columns $a_1 = (3, 1)$ and $a_2 = (1, 2)$; the gray arrow turns from $a_1$ to $a_2$ counter-clockwise. Right: the same two columns in the other order; now the turn is clockwise.](figure:square_to_parallelogram)

Now measure the parallelogram. *Normals, Areas and Lines Through Points* did this with the cross product of the plane, $u \times v = u_x v_y - u_y v_x$. Its size is the area of the parallelogram on $u$ and $v$. Its sign says which way you turn from $u$ to $v$: plus for counter-clockwise, minus for clockwise, on squared paper with $x$ to the right and $y$ up. Use the two columns of $A$, the first column first:

$$
\det A = a\,d - b\,c
$$

This number is the **determinant** of $A$: the signed area of the parallelogram that $A$ makes of the unit square.

## Every shape, not only the unit square

A matrix treats every part of the plane alike: the grid lines stay straight, parallel and evenly spaced. So every small square of the grid becomes a copy of the same parallelogram, each at its own place.

![Left: a disc and the cells of the grid inside it. Right: after the matrix with the columns $(3, 1)$ and $(1, 2)$, each cell is a copy of the parallelogram, and the disc is an ellipse.](figure:every_cell)

Every shape is made of small squares, so its area is multiplied by the same number:

$$
\text{signed area of the image} = \det A \cdot \text{signed area of the shape}
$$

The determinant is the **factor by which the map multiplies areas**. Its sign says whether the map turns the plane over. With a positive determinant, an outline that ran counter-clockwise still runs counter-clockwise. With a negative one, it now runs clockwise, as in a mirror.

## Example

$$
\det \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix} = 3 \cdot 2 - 1 \cdot 1 = 5
$$

This matrix makes every area 5 times as large, and it does not mirror. Swap its two columns and you get $1 \cdot 1 - 3 \cdot 2 = -5$: the same parallelogram, but now the map mirrors.

## The signed area of a triangle

A triangle is half of a parallelogram. As in *Normals, Areas and Lines Through Points*, the signed area of the triangle $X$, $Y$, $Z$, with its corners taken in this order, is half the cross product of the two edges that leave $X$:

$$
\tfrac{1}{2}\,(Y - X) \times (Z - X)
$$

It is positive when you go round $X$, $Y$, $Z$ counter-clockwise, and negative when you go round clockwise ($y$ up).

![One triangle, $X = (1, 1)$, $Y = (5, 2)$, $Z = (2, 4)$, with its corners in two orders. The arrows on the edges show the order. Blue: a positive area. Red: a negative area.](figure:signed_triangle)

For the left one, $(Y - X) \times (Z - X) = (4, 1) \times (1, 3) = 4 \cdot 3 - 1 \cdot 1 = 11$, so its signed area is $\tfrac{11}{2}$. In the order $X$, $Z$, $Y$ it is $-\tfrac{11}{2}$.

## Task

A warp has the matrix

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
