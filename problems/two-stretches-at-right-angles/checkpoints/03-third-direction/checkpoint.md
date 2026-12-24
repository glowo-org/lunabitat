---
title: The third direction for free
kind: answer
fields: [q3, lams, flow]
up_to_q3: scale
label_q3: "An eigenvector $q_3$ of the third eigenvalue of $T = {{ T | tex }}$: its entries for $x$, $y$ and $t$ from top to bottom, of any length"
label_lams: "The eigenvalues $\lambda_1$, $\lambda_2$, $\lambda_3$ of $T$ that belong to $q_1$, $q_2$, $q_3$, in this order from top to bottom"
label_flow: "The flow $(u, v)$, for which $(u, v, 1)$ is a multiple of $q_3$: $u$ at the top"
---
A video gives every pixel a third number: $I_t$ says how much brighter the pixel is than in the frame before. Put $(I_x, I_y, I_t)$ of each pixel of a window into one row of a table $G$. Then $T = G^\top G$ is a symmetric matrix with three rows, the structure tensor of a window that is watched over a few frames. Here is the tensor of such a window:

$$
T = {{ T | tex }}
$$

$T$ has three **different** eigenvalues, each with a direction in the space of $(x, y, t)$. Two of the directions are already computed for you, as unit eigenvectors:

$$
q_1 = {{ q1v_tex }} \qquad\qquad q_2 = {{ q2v_tex }}
$$

![Your $q_1$ (blue) and $q_2$ (orange) in the space of $(x, y, t)$. The two squares are the window in one frame and in the next: you look at the image from the front, and time runs away from you.](figure:two_of_three)

Along the third direction, $q_3$, the brightness of the window changes least, and a tracker takes that as the way the window moves. Scale $q_3$ so that its last entry is 1. Its first two entries are then the **flow** of the window: how far it moves in one frame, $u$ pixels to the right and $v$ pixels down.

$$
q_3 \ \text{ is a multiple of } \ \begin{bmatrix} u \\ v \\ 1 \end{bmatrix}
$$

## What to submit

- $q_3$: an eigenvector of the third eigenvalue, with its entries for $x$, $y$ and $t$ from top to bottom. Any length and either sign pass.
- $\lambda_1$, $\lambda_2$, $\lambda_3$: the eigenvalues of $q_1$, $q_2$ and $q_3$, in this order from top to bottom.
- The flow $(u, v)$, with $u$ at the top. It is exact: type a fraction as `7/3`.

<!-- hints -->
What angle does $q_3$ make with $q_1$ and $q_2$?

<!-- hint -->
And $\lambda_1$: what does $T$ do to $q_1$?
<!-- /hints -->
