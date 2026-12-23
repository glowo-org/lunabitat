---
title: A turn about the centre
kind: answer
fields: [M]
label_M: "The matrix $M$, three rows and three columns, that turns the image about its centre $c = ({{ about.c | join(', ') }})$ with the rotation $R = {{ about.R | tex }}$: entry by entry as you would write it on paper, the last row included"
---
A rotation matrix turns an image about the origin, its top-left corner, and much of the image leaves the frame. An augmentation wants a turn about the **centre**. It takes three steps:

1. Shift the image so that its centre comes to the origin.
2. Turn it about the origin with the rotation matrix.
3. Shift it back, so that the centre returns to where it was.

![The three steps on an image 8 pixels wide and 6 high, with a turn by $30^\circ$. The green point is the centre, $(4, 3)$.](figure:three_steps)

## A shift as a matrix

A shift moves the origin, so no matrix with two rows and two columns can do it. In [homogeneous coordinates](concept:homogeneous-coordinates), where the point $(x, y)$ is the vector $(x, y, 1)$, a matrix with three rows and three columns can, with $(0, 0, 1)$ as its last row:

$$
T(v) = \begin{bmatrix} 1 & 0 & v_x \\ 0 & 1 & v_y \\ 0 & 0 & 1 \end{bmatrix} \qquad \qquad \begin{bmatrix} a & b & 0 \\ c & d & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

$T(v)$ is the **translation** by the vector $v$: it sends every point $q$ to $q + v$. The second matrix does to $(x, y)$ what its block of four entries does, and shifts nothing. So you chain steps of both kinds as in checkpoint 1: by multiplying.

## Your image

Your image is in pixel coordinates: $x$ to the right, $y$ down, the origin in the top-left corner. Its centre is the point $c = ({{ about.c | join(", ") }})$. The turn is {% if about.kind == "quarter" %}a quarter turn{% elif about.kind == "half" %}a half turn{% else %}a rotation by about ${{ about.deg }}^\circ${% endif %}, with the matrix

$$
R = {{ about.R | tex }}
$$

![Left: your image and its centre $c$. Right: the columns of $R$, where it sends $e_1$ and $e_2$.](figure:your_image)

## Task

Write the single matrix $M$, with three rows and three columns, that does the three steps in this order, with your $c$ and your $R$: $M$ times $(x, y, 1)$ is the place, with a 1 below it, where the pixel at $(x, y)$ ends up.

## What to submit

$M$, entry by entry as you would write it on paper, the last row included.

<!-- hints -->
Write each of the three steps as a matrix with three rows. Which one meets the pixel $(x, y, 1)$ first? Where must that one stand in the product?

<!-- hint -->
Test your $M$ before you submit. A turn about the centre leaves the centre where it is. Where does your $M$ send $(c_x, c_y, 1)$?
<!-- /hints -->
