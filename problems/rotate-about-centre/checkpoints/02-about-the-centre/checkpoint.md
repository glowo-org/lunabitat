---
title: A turn about the centre
kind: answer
fields: [M]
label_M: "The matrix $M$, three rows and three columns, that turns the image about its centre $c = ({{ about.c | join(', ') }})$ with the rotation $R = {{ about.R | tex }}$: entry by entry as you would write it on paper, the last row included"
---
A rotation matrix turns the plane about the origin, and it has no choice: a matrix times the zero vector is the zero vector, so the origin stays where it is. The origin of an image is its top-left corner. Turn a photo with a rotation matrix alone and it swings about that corner, most of it out of the frame. An augmentation wants a turn about the **centre** of the image.

That takes a shift, and a shift is not a linear map, because it moves the origin. No matrix with two rows and two columns can perform one.

## One more coordinate

The way out is the one that *Normals, Areas and Lines Through Points* used for pixels: write the point $(x, y)$ as the vector $(x, y, 1)$, its **homogeneous coordinates**. A matrix with three rows and three columns whose last row is $(0, 0, 1)$ then does a linear map and a shift in one go:

$$
\begin{bmatrix} a & b & t_x \\ c & d & t_y \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} a x + b y + t_x \\ c x + d y + t_y \\ 1 \end{bmatrix}
$$

The block of four entries in the top left acts on $(x, y)$ as a matrix always did. The last column is added to the result. The 1 at the bottom stays a 1, so the next matrix of this kind finds the point in the form it expects. Two special cases are worth a name:

$$
T(v) = \begin{bmatrix} 1 & 0 & v_x \\ 0 & 1 & v_y \\ 0 & 0 & 1 \end{bmatrix} \qquad \qquad \begin{bmatrix} a & b & 0 \\ c & d & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

$T(v)$ is the **translation** by the vector $v$: it sends every point $q$ to $q + v$. The second matrix is a linear map of the plane dressed in three rows and three columns: it shifts nothing.

Now a shift is a matrix too, so steps of both kinds are chained as in checkpoint 1, by multiplying.

## Your image

The centre of the image is the point $c = ({{ about.c | join(", ") }})$, in pixel coordinates. The turn is {% if about.kind == "quarter" %}a quarter turn{% elif about.kind == "half" %}a half turn{% else %}a rotation by an angle of about ${{ about.deg }}^\circ${% endif %}, with the matrix

$$
R = {{ about.R | tex }}
$$

As it stands, $R$ turns about the origin. A turn about the centre is made of three steps:

1. shift the image so that its centre comes to the origin;
2. turn it about the origin with $R$;
3. shift it back, so that the origin returns to where the centre was.

## Task

Write the single matrix $M$, with three rows and three columns, that does these three steps in this order: $M$ times $(x, y, 1)$ is the place, with a 1 below it, where the pixel at $(x, y)$ ends up.

## What to submit

$M$, entry by entry as you would write it on paper: the form shows three rows of three boxes, and the last row is typed like the others.
