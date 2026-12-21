---
title: A prior from the last frame
kind: answer
fields: [flow]
label_flow: "The flow of your edge window, damped with $\lambda = {{ k4.lam }}$ towards the prior $f_0 = {{ k4.prior_pair }}$: $u$ in the top box, $v$ in the bottom box"
---
## A better belief than zero

The made-up pixels of damping said $u = 0$ and $v = 0$. That is a belief about the motion, held before any pixel is looked at: "the window does not move". Such a belief is called a **prior**.

A tracker has a better one. It has just tracked the same point from the frame before, and things rarely change their motion from one frame to the next. So let the made-up pixels say "the window moves as it did last time". Call the flow of the last frame $f_0 = (u_0, v_0)$. The made-up pixels now say $u = u_0$ and $v = v_0$, each with the weight $\lambda$.

Their gradients are still $(1, 0)$ and $(0, 1)$, so the matrix gets $\lambda$ on its diagonal as before. Only their $b$ has changed, from 0 to $u_0$ and $v_0$. By the rule of checkpoint 1, a row with the weight $\lambda$ adds $\lambda$ times its $b$ times its gradient to the right-hand side:

$$
(A^\top A + \lambda I)\,f = A^\top b + \lambda\,f_0
$$

The flow that solves this makes $\sum_i e_i^2 + \lambda\,\lVert f - f_0 \rVert^2$ as small as it can be: the leftovers of the real pixels, plus a price on the distance from the prior. With $f_0 = (0, 0)$ it is the damping of the last two checkpoints.

Here is the small case of checkpoint 2 once more: the gradients $(1, 1)$ and $(2, 2)$, $b = (2, 6)$, and $\lambda = 2$. Let the prior be $f_0 = (5, -1)$. The right-hand side becomes $(14, 14) + 2 \cdot (5, -1) = (24, 12)$:

$$
\begin{bmatrix} 7 & 5 \\ 5 & 7 \end{bmatrix} f = \begin{bmatrix} 24 \\ 12 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{9}{2} \\[0.35em] -\tfrac{3}{2} \end{bmatrix}
$$

## The edge window again

Take your edge window of checkpoint 2, the one whose data could not decide:

{% for q in k4.pixels -%}
- pixel {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, so ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
Its plain sums are those of checkpoint 2:

$$
A^\top A = {{ k4.N | tex }} \qquad A^\top b = {{ k4.r | tex }}
$$

In the last frame this point moved by $f_0 = {{ k4.prior_pair }}$.

![Your edge window in the plane of flows: the three parallel lines of its pixels, and the prior $f_0$, the flow of the last frame, as a point. Pixel 1 is blue, pixel 2 orange, pixel 3 teal.](figure:edge_prior)

## Task

Find the flow of your edge window, damped towards the prior $f_0 = {{ k4.prior_pair }}$ with $\lambda = {{ k4.lam }}$. This $\lambda$ is not the one of checkpoint 2.

## What to submit

The flow: $u$ in the top box, $v$ in the bottom box. Type a fraction as a fraction, such as `-19/11`.

The checkpoint passes when the flow is right. A check before you send: put your flow into both equations of $(A^\top A + \lambda I)\,f = A^\top b + \lambda\,f_0$.
