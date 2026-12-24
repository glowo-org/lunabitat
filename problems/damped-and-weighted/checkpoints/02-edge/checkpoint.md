---
title: A window on an edge
kind: answer
fields: [normal, flow]
label_normal: "The normal flow of your edge window, the shortest of all its least-squares flows: $u$ in the top box, $v$ in the bottom box"
label_flow: "The damped flow of the same window for $\lambda = {{ k2.lam }}$: $u$ in the top box, $v$ in the bottom box"
---
The tracker moves on to a point on a straight edge. In this step you see what least squares can still say about such a window, and how two more equations give it a single answer.

## Three pixels that say the same thing

{% for q in k2.pixels -%}
- pixel {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, so ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
On an edge the brightness changes across the edge and not along it. So your three gradients are multiples of one direction, and the three lines are parallel:

![The three lines of your edge window in the plane of flows: pixel 1 blue, pixel 2 orange, pixel 3 teal. Noise keeps them from being one and the same line.](figure:edge_lines)

The lines run along the edge. Slide a flow along one of them, and the pixel does not notice: no pixel of the window sees motion along the edge.

## The shortest flow

As a system, your window is

$$
A = {{ k2.A | tex }} \qquad b = {{ k2.b | tex }}
$$

You will find that the second normal equation is a multiple of the first. So $A^\top A$ has no inverse, and the solutions of $A^\top A\,f = A^\top b$ fill a whole line. They all leave the same leftovers, so the data cannot choose among them.

A tracker that must answer takes the **shortest** of these flows, the **normal flow**. It leads from the origin straight to the line, at a right angle to it, so it points across the edge. You find it as you found the foot of a perpendicular in *Along the Line and Away from It*.

Here is a small case, two pixels with the gradients $(1, 1)$ and $(2, 2)$, and $b = (2, 6)$:

$$
A^\top A = \begin{bmatrix} 5 & 5 \\ 5 & 5 \end{bmatrix} \qquad A^\top b = \begin{bmatrix} 14 \\ 14 \end{bmatrix}
$$

Both normal equations say $5u + 5v = 14$. The shortest flow on this line is a multiple of the direction across the edge, $c\,(1, 1)$, with $5c + 5c = 14$. So the normal flow is $\left(\tfrac{7}{5},\ \tfrac{7}{5}\right)$.

<!-- page -->

## Damping

A tracker does not know in advance which of its windows lie on an edge. It needs one formula that works for all of them.

The idea is to add equations until the system can decide. Add two made-up pixels to the window. The first sees motion to the right only, and says that there is none: $u = 0$. The second sees motion downwards only, and says the same: $v = 0$. Give each of them a weight, and call it $\lambda$.

![The small case with the two made-up pixels under it. Their gradients are $(1, 0)$ and $(0, 1)$, and their $b$ is 0. The second table holds the weight of each row.](figure:made_up_cells)

You know from checkpoint 1 what a weighted row adds to the normal equations. The row with the gradient $(1, 0)$ adds $\lambda$ to the top left entry of the matrix, and the row with $(0, 1)$ adds $\lambda$ to the bottom right entry. Both have $b = 0$, so the right-hand side gets nothing:

$$
(A^\top A + \lambda I)\,f = A^\top b
$$

This is **damped** or **regularised** least squares, in statistics also ridge regression. Its flow makes $\sum_i e_i^2 + \lambda\,(u^2 + v^2)$ as small as it can be: the leftovers of the real pixels, plus a price on the length of the flow.

With the made-up pixels in the window every direction is seen, so for every $\lambda$ above 0 there is exactly one solution. In the small case, with $\lambda = 2$:

$$
\begin{bmatrix} 7 & 5 \\ 5 & 7 \end{bmatrix} f = \begin{bmatrix} 14 \\ 14 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{7}{6} \\[0.35em] \tfrac{7}{6} \end{bmatrix}
$$

## What to submit

For your edge window:

- The normal flow: $u$ in the top box, $v$ in the bottom box.
- The damped flow for $\lambda = {{ k2.lam }}$, in the same order.

<!-- hints -->
A common factor in a normal equation? For the damped flow, divide only after adding $\lambda$.
<!-- /hints -->
