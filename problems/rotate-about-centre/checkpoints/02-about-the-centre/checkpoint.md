---
title: A turn about the centre
kind: answer
fields: [M]
label_M: "The matrix $M$, three rows and three columns, that turns the image about its centre $c = ({{ about.c | join(', ') }})$ with the rotation $R = {{ about.R | tex }}$: entry by entry as you would write it on paper, the last row included"
---
Turn a photo with a rotation matrix and look at what happens. A matrix times the zero vector is the zero vector, so the origin cannot move. In an image, the origin is the top-left corner. So the photo swings about that corner, and much of it leaves the frame.

![An image 8 pixels wide and 6 high, turned by $30^\circ$ with a rotation matrix alone (dashed: before).](figure:about_corner)

An augmentation wants a turn about the **centre** of the image. For that you need a shift, and a shift is not a linear map, because it moves the origin. No matrix with two rows and two columns can do it.

## One more coordinate

The fix is the one that *Normals, Areas and Lines Through Points* used for pixels: write the point $(x, y)$ as the vector $(x, y, 1)$, its **homogeneous coordinates**. Then a matrix with three rows and three columns, whose last row is $(0, 0, 1)$, does a linear map and a shift at once:

$$
\begin{bmatrix} a & b & t_x \\ c & d & t_y \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} a x + b y + t_x \\ c x + d y + t_y \\ 1 \end{bmatrix}
$$

Look at the parts. The block of four entries at the top left acts on $(x, y)$ as a matrix always did. The last column is added to the result. The 1 at the bottom stays a 1, so the next matrix of this kind gets the point in the form it expects. Two special cases have names:

$$
T(v) = \begin{bmatrix} 1 & 0 & v_x \\ 0 & 1 & v_y \\ 0 & 0 & 1 \end{bmatrix} \qquad \qquad \begin{bmatrix} a & b & 0 \\ c & d & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

$T(v)$ is the **translation** by the vector $v$: it sends every point $q$ to $q + v$. For example, $T(v)$ with $v = (2, -1)$ sends $(5, 5)$ to $(7, 4)$. The second matrix is a linear map of the plane written with three rows and three columns: it shifts nothing.

Now a shift is a matrix too, so you chain steps of both kinds as in checkpoint 1: by multiplying.

## A turn about the centre, in three steps

Here is the plan, on the small image above. Its centre is $c = (4, 3)$.

1. Shift the image so that its centre comes to the origin.
2. Turn it about the origin with the rotation matrix.
3. Shift it back, so that the centre returns to where it was.

![The three steps on the image 8 by 6, with a turn by $30^\circ$. The green point is the centre.](figure:three_steps)

## Your image

Your image is in pixel coordinates: $x$ to the right, $y$ down, the origin in the top-left corner. Its centre is the point $c = ({{ about.c | join(", ") }})$. The turn is {% if about.kind == "quarter" %}a quarter turn{% elif about.kind == "half" %}a half turn{% else %}a rotation by about ${{ about.deg }}^\circ${% endif %}, with the matrix

$$
R = {{ about.R | tex }}
$$

![Left: your image and its centre $c$. Right: the columns of $R$, where it sends $e_1$ and $e_2$ (faint).](figure:your_image)

On its own, $R$ turns about the origin. You want the three steps above, with your $c$ and your $R$.

## Task

Write the single matrix $M$, with three rows and three columns, that does the three steps in this order: $M$ times $(x, y, 1)$ is the place, with a 1 below it, where the pixel at $(x, y)$ ends up.

## What to submit

$M$, entry by entry as you would write it on paper: the form shows three rows of three boxes, and you type the last row like the others.
