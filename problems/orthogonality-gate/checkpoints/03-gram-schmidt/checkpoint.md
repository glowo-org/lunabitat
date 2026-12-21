---
title: "Gram–Schmidt: a rotation from two raw edges"
kind: answer
skills: [gram-schmidt]
fields: [R, T]
label_R: "The rotation $R$ with the columns $q_1$, $q_2$ and $q_1 \times q_2$, where the Gram–Schmidt process makes $q_1$ and $q_2$ from $a_1 = {{ a1 | tex }}$ and $a_2 = {{ a2 | tex }}$, in this order: three rows of three boxes, entry by entry as you would write it on paper, a fraction as it is, for example 5/11"
label_T: "The matrix $T$ with $A = QT$, where $A$ has the columns $a_1$, $a_2$ and $Q$ has the columns $q_1$, $q_2$: upper triangular with a positive diagonal, two rows of two boxes, the zero too"
---
Now the marker in space. From the corners of the marker in the image and the calibration of the camera, a program has worked out two vectors of space: $a_1$ points along the first edge of the marker, and $a_2$ along the second. They are written in camera coordinates.

$$
a_1 = {{ a1 | tex }} \qquad a_2 = {{ a2 | tex }}
$$

![Your $a_1$ (blue) and $a_2$ (orange), with the axes of the camera: $x$ to the right, $y$ down, $z$ forward. A dashed line joins a tip to the plane $y = 0$, the level of the camera, when the tip is not on it.](figure:your_edges)

The marker is a square. So the two vectors should have the same length and stand at a right angle. They do not, because the corners were measured in noisy pixels. Real noise is small. Yours is large, so that the numbers stay whole.

## Conventions

The **rotation of the marker** is the matrix

$$
R = \begin{bmatrix} q_1 & q_2 & q_1 \times q_2 \end{bmatrix}
$$

where the Gram–Schmidt process makes $q_1$ and $q_2$ from $a_1$ and $a_2$, in this order: $q_1$ keeps the direction of $a_1$.

The same process writes the two raw vectors as a product,

$$
A = Q\,T \qquad A = \begin{bmatrix} a_1 & a_2 \end{bmatrix} \qquad Q = \begin{bmatrix} q_1 & q_2 \end{bmatrix}
$$

with $T$ upper triangular: a zero below its diagonal, and positive numbers on it.

## What to submit

- $R$: three rows of three boxes, entry by entry as you would write it on paper.
- $T$: two rows of two boxes. Fill every box, the zero too.

Both must be exact. Every entry of $R$ is a fraction; type it as it is, for example `5/11`.
