---
title: Three pixels
kind: answer
fields: [d, area]
label_d: "$d$, the $z$ entry of $(B - A) \times (C - A)$, for the pixels $A = ({{ pix_a | join(', ') }})$, $B = ({{ pix_b | join(', ') }})$ and $C = ({{ pix_c | join(', ') }})$"
label_area: "The signed area of the triangle $ABC$ as the screen shows it: its area, with a plus sign if $C$ is on the left of the walk from $A$ to $B$ on the screen, and a minus sign if it is on the right"
---
## The cross product in the plane

Take two arrows of the plane, $u$ and $v$, and lay them flat in space: give each a third entry, 0. Their cross product is perpendicular to the plane, so only its $z$ entry is left:

$$
\begin{bmatrix} u_x \\ u_y \\ 0 \end{bmatrix} \times \begin{bmatrix} v_x \\ v_y \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ u_x v_y - u_y v_x \end{bmatrix}
$$

The number $u_x v_y - u_y v_x$ is the **2D cross product**. Its size is the area of the parallelogram of $u$ and $v$. Its sign tells you a side: on squared paper, with $x$ to the right and $y$ up, it is positive when the turn from $u$ to $v$ is counter-clockwise, that is, when $v$ points to the left of $u$.

![The arrows $u = (3, 1)$ and $v = (1, 2)$ on squared paper, $y$ up. The turn from $u$ to $v$ is counter-clockwise, and $3 \cdot 2 - 1 \cdot 1 = 5$ is positive.](figure:paper_left)

For three points $A$, $B$, $C$, take $u = B - A$ and $v = C - A$, and call their 2D cross product $d$. On squared paper, $d > 0$ means that $C$ lies to the left of someone who walks from $A$ to $B$, and $d < 0$ that it lies to the right. Half of $d$ is then the **signed area** of the triangle $ABC$.

## Your pixels

$$
A = ({{ pix_a | join(', ') }}) \qquad B = ({{ pix_b | join(', ') }}) \qquad C = ({{ pix_c | join(', ') }})
$$

These are pixels $(x, y)$ of an image: column $x$, row $y$, with the rows counted from the top. So on a screen, $y$ points **down**. The formula for $d$ only sees numbers. What its sign means for left and right on a screen is for you to work out.

![Your three pixels on the screen, $y$ down. Blue: $B - A$. Orange: $C - A$.](figure:your_pixels)

## What to submit

- $d$, the $z$ entry of $(B - A) \times (C - A)$, with the two factors in this order: one whole number.
- The signed area of the triangle $ABC$ as the screen shows it: one number, with its sign. Look at the image on the screen and walk from $A$ to $B$. The area has a **plus sign if $C$ is on your left** (then $A$, $B$, $C$ go round counter-clockwise on the screen), and a minus sign if $C$ is on your right.

## Note

A sign rule is easy to get the wrong way round. Three pixels that you can picture, such as $(0, 0)$, $(1, 0)$ and $(0, 1)$, settle it in a few seconds.
