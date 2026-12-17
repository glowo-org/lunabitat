---
title: Three pixels
kind: answer
fields: [d, area]
label_d: "$d$, the $z$ entry of $(B - A) \times (C - A)$, for the pixels $A = ({{ pix_a | join(', ') }})$, $B = ({{ pix_b | join(', ') }})$ and $C = ({{ pix_c | join(', ') }})$"
label_area: "The signed area of the triangle $ABC$ as the screen shows it: its area, with a plus sign if $C$ is on the left of the walk from $A$ to $B$ on the screen, and a minus sign if it is on the right"
---
## The cross product in the plane

Take two arrows of the plane, $u$ and $v$, and lay them flat in space: give each a third entry, 0. Now they lie on the floor, $z = 0$. Their cross product must be perpendicular to the floor, so it points straight up or straight down, along the $z$ axis. Two of its entries are 0:

$$
\begin{bmatrix} u_x \\ u_y \\ 0 \end{bmatrix} \times \begin{bmatrix} v_x \\ v_y \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ u_x v_y - u_y v_x \end{bmatrix}
$$

![The arrows $u = (3, 1)$ and $v = (1, 2)$ lying on the floor. Their cross product stands straight up, and its height, $3 \cdot 2 - 1 \cdot 1 = 5$, is the area of their parallelogram.](figure:flat_cross)

The one number that is left, $u_x v_y - u_y v_x$, is the **2D cross product**. It keeps two meanings from checkpoint 1.

- **Its size** is the area of the parallelogram of $u$ and $v$.
- **Its sign** tells you a side. On squared paper, with $x$ to the right and $y$ up, it is positive when the turn from $u$ to $v$ is counter-clockwise, that is, when $v$ points to the left of $u$.

![The same two arrows on squared paper, $y$ up. The turn from $u$ to $v$ is counter-clockwise, $v$ points to the left of $u$, and the 2D cross product, 5, is positive.](figure:paper_left)

For three points $A$, $B$, $C$, take $u = B - A$ and $v = C - A$:

$$
d = (b_x - a_x)(c_y - a_y) - (b_y - a_y)(c_x - a_x)
$$

On squared paper, $d > 0$ means that $C$ lies to the left of someone who walks from $A$ to $B$; $d < 0$ means that it lies to the right; and $d = 0$ means that the three points are on one line. Half of $d$, $\tfrac{d}{2}$, is the **signed area** of the triangle $ABC$.

## On a screen

An image does not have the axes of squared paper. The pixel $(x, y)$ is in column $x$ and row $y$, and rows are counted from the top. So on a screen, $y$ points **down**.

The formula for $d$ only sees numbers. It does not know which way they will be drawn. What its sign means for left and right on a screen is for you to work out.

## Your pixels

Three pixels of an image, as $(x, y)$ with $x$ to the right and $y$ down:

$$
A = ({{ pix_a | join(', ') }}) \qquad B = ({{ pix_b | join(', ') }}) \qquad C = ({{ pix_c | join(', ') }})
$$

![Your three pixels on the screen, $y$ down. Blue: $B - A$. Orange: $C - A$.](figure:your_pixels)

## Task

1. Compute $d$, the $z$ entry of $(B - A) \times (C - A)$, with the two factors in this order.
2. Find the signed area of the triangle $ABC$ as the screen shows it. Look at the image on the screen and walk from $A$ to $B$. The signed area is the area of the triangle with a **plus sign if $C$ is on your left** (then $A$, $B$, $C$ go round counter-clockwise on the screen), and with a minus sign if $C$ is on your right.

## What to submit

- $d$: one whole number.
- The signed area, as the screen shows it: one number, with its sign.

## Note

A sign rule is easy to get the wrong way round. Three pixels that you can picture, such as $(0, 0)$, $(1, 0)$ and $(0, 1)$, settle it in a few seconds.
