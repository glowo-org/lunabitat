---
title: A prior from the last frame
kind: answer
fields: [flow]
label_flow: "The flow of your edge window, damped with $\lambda = {{ k4.lam }}$ towards the prior $f_0 = {{ k4.prior_pair }}$: $u$ in the top box, $v$ in the bottom box"
---
The made-up pixels of damping said $u = 0$ and $v = 0$. That is a belief, held before any pixel is looked at: "the window does not move". Such a belief is called a **prior**.

A tracker has a better one. It has just tracked the same point from the frame before, and things rarely change their motion from one frame to the next. So let the made-up pixels say "the window moves as it did last time".

## Another $b$ for the made-up pixels

Call the flow of the last frame $f_0 = (u_0, v_0)$. The made-up pixels now say $u = u_0$ and $v = v_0$, each with the weight $\lambda$. Their gradients are the same, so the matrix gets $\lambda$ on its diagonal as before. Only their $b$ has changed. By the rule of checkpoint 1, a row adds its weight times its $b$ times its gradient to the right-hand side:

$$
(A^\top A + \lambda I)\,f = A^\top b + \lambda\,f_0
$$

The flow that solves this makes $\sum_i e_i^2 + \lambda\,\lVert f - f_0 \rVert^2$ as small as it can be: the price is now on the distance from the prior.

Take the small case of checkpoint 2 once more, with $\lambda = 2$ and the prior $f_0 = (5, -1)$. The right-hand side becomes $(14, 14) + 2 \cdot (5, -1) = (24, 12)$:

$$
\begin{bmatrix} 7 & 5 \\ 5 & 7 \end{bmatrix} f = \begin{bmatrix} 24 \\ 12 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{9}{2} \\[0.35em] -\tfrac{3}{2} \end{bmatrix}
$$

## The edge window again

Your edge window of checkpoint 2, the one whose data could not decide, has the plain sums

$$
A^\top A = {{ k4.N | tex }} \qquad A^\top b = {{ k4.r | tex }}
$$

In the last frame this point moved by $f_0 = {{ k4.prior_pair }}$.

![Your edge window in the plane of flows: the three parallel lines of its pixels, and the prior $f_0$, the flow of the last frame, as a point.](figure:edge_prior)

## What to submit

The flow of your edge window, damped towards the prior $f_0 = {{ k4.prior_pair }}$ with $\lambda = {{ k4.lam }}$: $u$ in the top box, $v$ in the bottom box. This $\lambda$ is not the one of checkpoint 2.
