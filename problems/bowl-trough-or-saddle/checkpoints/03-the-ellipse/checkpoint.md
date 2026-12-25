---
title: The ellipse
kind: answer
fields: [half, far]
label_half: "The two half-axes of the ellipse $E(d) = {{ k }}$, for $E(d) = d^\top M\, d$ with $M = {{ M | tex }}$: the long one in the top box, the short one in the bottom box"
label_far: "A point of that ellipse farthest from the origin, as a shift $d$: $u$ in the top box, $v$ in the bottom box"
up_to_far: sign
---
A camera has noise. Say that noise alone can make the matching error as large as $k$. Then every shift $d$ with $E(d) \le k$ looks to the tracker like no shift at all, and it may take any of them for the right place.

These shifts fill a region around the origin. Its border is the **level curve** $E(d) = k$, where the surface has the height $k$. For a bowl this curve is an ellipse with its centre at the origin. Its **long half-axis** is the distance from the centre to the farthest point of the ellipse, and its **short half-axis** the distance to the nearest point.

## Your numbers

From checkpoint 2 you know $M$ along its own axes:

$$
M = {{ M | tex }} \qquad \lambda_1 = {{ lam1 }}, \ q_1 = {{ sh.q1 }} \qquad \lambda_2 = {{ lam2 }}, \ q_2 = {{ sh.q2 }}
$$

The noise level is $k = {{ k }}$.

And here is the window behind your matrix: {{ sh.windows }} pixels, each with its brightness gradient $(I_x, I_y)$. Its structure tensor is your $M$. You do not need it for the answer; the next page draws the ellipse over it.

![Your window. Each pixel is shaded the way its brightness grows, with its gradient as an arrow; $I_y$ counts downwards.](figure:your_window)

## Task

1. Find the two half-axes of the ellipse $E(d) = {{ k }}$.
2. Find the largest shift that still looks like no shift: a point of the ellipse farthest from the origin.

## What to submit

- The half-axes: the long one in the top box, the short one in the bottom box.
- The farthest point: $u$ in the top box and $v$ in the bottom box. The ellipse has two such points, opposite each other, and either passes.

Type a root as it is: $\tfrac{3}{\sqrt{34}}$ is `3/sqrt(34)`.

<!-- hints -->
In which direction does $E$ rise most slowly?

<!-- hint -->
A shift $r$ times as long: what happens to $E$?
<!-- /hints -->
