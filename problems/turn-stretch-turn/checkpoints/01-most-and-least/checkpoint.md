---
title: The most and the least a warp stretches
kind: answer
fields: [G, sigmas]
label_G: "$G = A^\top A$ for $A = {{ A | tex }}$, entry by entry as you would write it on paper"
label_sigmas: "The singular values of $A = {{ A | tex }}$: the largest stretch $\sigma_1$ in the top box, the smallest stretch $\sigma_2$ in the bottom box"
---
Here is the warp between your two views of a patch:

$$
A = {{ A | tex }}
$$

Take a step of length 1 in the first view: a unit vector $x$. In the second view it is the step $Ax$. Its new length $\lVert Ax \rVert$ says how much the warp **stretches** the direction of $x$.

![The unit circle holds every step of length 1; the two short arrows are $e_1 = (1, 0)$ and $e_2 = (0, 1)$. The columns of your $A$ are where these two land: $Ae_1$ (blue) and $Ae_2$ (orange).](figure:your_columns)

Two stretches are in the matrix already. The columns of $A$ are $Ae_1$ and $Ae_2$, so your warp stretches $e_1$ by ${{ w_col1 }}$ and $e_2$ by ${{ w_col2 }}$. It stretches some other direction more than both, and some other direction less than both.

The largest stretch and the smallest have a name. They are the **singular values** of $A$, written $\sigma_1 \ge \sigma_2$:

$$
\sigma_1 = \text{the largest } \lVert Ax \rVert, \qquad \sigma_2 = \text{the smallest } \lVert Ax \rVert, \qquad \text{over all } x \text{ with } \lVert x \rVert = 1
$$

A length has a square root in it, so work with its square: $\lVert Ax \rVert^2 = (Ax) \cdot (Ax)$.

## Task

1. Compute $G = A^\top A$, the transpose of $A$ times $A$.
2. Find the two singular values of $A$.

## What to submit

- $G$: two rows of two boxes, entry by entry as you would write it on paper.
- The singular values: $\sigma_1$, the largest stretch, in the top box and $\sigma_2$ in the bottom box. For your $A$ both are whole numbers.

<!-- hints -->
Can you find $G$ inside $(Ax) \cdot (Ax)$?

<!-- hint -->
Which error in *Bowl, Trough or Saddle* looked like this?
<!-- /hints -->
