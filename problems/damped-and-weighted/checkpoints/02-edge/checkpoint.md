---
title: A window on an edge
kind: answer
fields: [normal, flow]
label_normal: "The normal flow of your edge window, the shortest of all its least-squares flows: $u$ in the top box, $v$ in the bottom box"
label_flow: "The damped flow of the same window for $\lambda = {{ k2.lam }}$: $u$ in the top box, $v$ in the bottom box"
---
## Three pixels that say the same thing

The tracker moves on to another point, and this one lies on a straight edge. The window around it has three pixels again:

{% for q in k2.pixels -%}
- pixel {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, so ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
Look at the three gradients. On an edge the brightness changes across the edge and not along it, so every gradient points across the edge. Yours are all multiples of one direction.

A pixel's line in the plane of flows stands at a right angle to its gradient. Three gradients in one direction give three parallel lines:

![The three lines of your edge window in the plane of flows: pixel 1 blue, pixel 2 orange, pixel 3 teal. They are parallel. Noise keeps them from being one and the same line.](figure:edge_lines)

At the start of the problem you saw an edge through a window. This is the same situation, drawn in the plane of flows. Slide a flow along one of these lines, and the pixel does not notice. The direction of the lines is the direction of the edge, and no pixel of the window sees motion along it.

## What least squares makes of it

Write $A$ and $b$ as before, and form the normal equations $A^\top A\,f = A^\top b$:

$$
A = {{ k2.A | tex }} \qquad b = {{ k2.b | tex }}
$$

You will find that the second normal equation is a multiple of the first. So there is one equation for two unknowns, and $A^\top A$ has no inverse: its determinant is 0. As in *None, One or a Line of Them*, the solutions fill a whole line. It is parallel to the three lines of the pixels and lies between them.

Every flow on that line is a least-squares flow. They all leave the same leftovers, so the data cannot choose among them.

A tracker that must answer takes the **shortest** of them: the flow from the origin straight to that line, at a right angle to it. It points across the edge, along the gradients, and has no part along the edge. It is called the **normal flow**. You find it as you found the foot of a perpendicular in *Along the Line and Away from It*.

Here is a small case, with two pixels. Their gradients are $(1, 1)$ and $(2, 2)$, and $b = (2, 6)$:

$$
A^\top A = \begin{bmatrix} 5 & 5 \\ 5 & 5 \end{bmatrix} \qquad A^\top b = \begin{bmatrix} 14 \\ 14 \end{bmatrix}
$$

Both normal equations say $5u + 5v = 14$. That is the line $u + v = \tfrac{14}{5}$. The shortest flow on it is a multiple of the direction $(1, 1)$ across the edge: $c\,(1, 1)$ with $c + c = \tfrac{14}{5}$. So the normal flow is $\left(\tfrac{7}{5},\ \tfrac{7}{5}\right)$.

<!-- page -->

## Damping

Picking the shortest flow by hand is not a method. A tracker does not know in advance which of its windows lie on an edge, and most windows are something between an edge and a corner. It needs one formula that works for all of them.

The idea is to add equations until the system can decide. Add two made-up pixels to the window. The first sees motion to the right only, and says that there is none: $u = 0$. The second sees motion downwards only, and says the same: $v = 0$. Together they say "the window does not move". Give each of them a weight, and call it $\lambda$.

![The example window with the two made-up pixels under it. Their gradients are $(1, 0)$ and $(0, 1)$, and their $b$ is 0. The second table holds the weight of each row.](figure:made_up_cells)

You know from checkpoint 1 what a weighted row adds to the normal equations. A row with the gradient $(1, 0)$ and the weight $\lambda$ adds $\lambda$ to the top left entry of the matrix. The row with $(0, 1)$ adds $\lambda$ to the bottom right entry. Both have $b = 0$, so the right-hand side gets nothing:

$$
(A^\top A + \lambda I)\,f = A^\top b
$$

This is **damped** least squares. Other names are **regularised** least squares, Tikhonov regularisation, and in statistics ridge regression. Its flow makes $\sum_i e_i^2 + \lambda\,(u^2 + v^2)$ as small as it can be: the leftovers of the real pixels, plus a price on the length of the flow.

The made-up pixels have gradients in two directions. With them in the window, every direction is seen, and the matrix always has an inverse.

Go on with the small case, and take $\lambda = 2$:

$$
\begin{bmatrix} 7 & 5 \\ 5 & 7 \end{bmatrix} f = \begin{bmatrix} 14 \\ 14 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{7}{6} \\[0.35em] \tfrac{7}{6} \end{bmatrix}
$$

![The small case. The two pixels are the blue and the orange line. Every flow on the dashed green line is a least-squares flow, and the green arrow is the shortest of them, the normal flow. The dot is the damped flow for $\lambda = 2$.](figure:edge_example)

Now one formula works for every window, and it always has exactly one solution.

## Task

For your edge window:

1. Find the normal flow: the shortest of all the flows that solve $A^\top A\,f = A^\top b$.
2. Find the damped flow for $\lambda = {{ k2.lam }}$: the solution of $(A^\top A + \lambda I)\,f = A^\top b$.

A tip for the arithmetic: when every number of an equation has a common factor, divide by it before you go on.

## What to submit

- The normal flow: $u$ in the top box, $v$ in the bottom box.
- The damped flow, in the same order.

Type a fraction as a fraction, such as `13/11`. The checkpoint passes when both flows are right.
