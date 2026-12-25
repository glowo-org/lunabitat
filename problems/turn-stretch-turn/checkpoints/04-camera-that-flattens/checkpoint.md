---
title: A camera that flattens
kind: answer
fields: [sigmas, look, u1]
up_to_look: scale
up_to_u1: scale
label_sigmas: "The singular values of $P = {{ P | tex }}$: $\sigma_1$ in the top box, $\sigma_2$ in the bottom box. Type a root as `sqrt(41)`"
label_look: "A vector of space that $P$ sends to $(0, 0)$, not the zero vector: its three entries from top to bottom, of any length"
label_u1: "The direction, in the image, of the long half-axis of the ellipse that the unit sphere is drawn as: two entries, of any length"
---
*Where the Basis Lands* drew space on paper with a matrix of two rows and three columns. A camera that looks at a small object from far away draws it in the same way: the point $X$ of space is drawn at the point $PX$ of the image.

$$
P = {{ P | tex }}
$$

![Left: space, with $e_1$, $e_2$, $e_3$ and the sphere of all steps of length 1. Right: the image, with the three arrows that your $P$ draws for them. They are the columns of $P$.](figure:camera_axes)

A step $X$ of length 1 in space is drawn as the arrow $PX$ of the image. All these steps together are the unit sphere, and $P$ draws it as a filled ellipse. Its two half-axes have the lengths $\sigma_1 \ge \sigma_2$, the **singular values** of $P$. So $\sigma_1$ is the longest that a step of length 1 can be drawn.

One thing is new. The camera flattens space: the whole line of space along which it looks lands on the single point $(0, 0)$. So the smallest length is now 0, and $\sigma_2$ is not that: it is the short half-axis of the ellipse.

## Task

1. Find the singular values $\sigma_1$ and $\sigma_2$ of $P$.
2. Find a vector along the line that $P$ sends to the point $(0, 0)$.
3. Find the direction, in the image, of the long half-axis of the ellipse: the direction in which the longest drawing points.

## What to submit

- $\sigma_1$ in the top box and $\sigma_2$ in the bottom box. A singular value may be a square root: type it as `sqrt(41)`.
- The vector of space: three entries from top to bottom. Any length and either sign pass, but not the zero vector.
- The direction in the image: two entries, $x$ at the top. Any length and either sign pass.

<!-- hints -->
$P$ and $P^\top$ multiply in two orders.

<!-- hint -->
Earlier, which of the two products had the $u$'s as eigenvectors?
<!-- /hints -->
