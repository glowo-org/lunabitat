---
title: The directions
kind: answer
fields: [v_small, v_large]
label_v_small: "An eigenvector $v_1$ of $A = {{ A | tex }}$ for the eigenvalue $\lambda_1 = {{ sh.l1 }}$: any arrow on its line, except the zero vector"
label_v_large: "An eigenvector $v_2$ of $A$ for the eigenvalue $\lambda_2 = {{ sh.l2 }}$: any arrow on its line, except the zero vector"
up_to_v_small: scale
up_to_v_large: scale
---
Each eigenvalue has a direction of its own. For an eigenvalue $\lambda$, the eigenvectors are the nonzero arrows $v$ with

$$
(A - \lambda I)\,v = 0
$$

That is the null space of the matrix $A - \lambda I$: everything that this matrix sends to zero. Its determinant is 0, so its null space holds more than the zero vector. It is a whole line through the origin.

## Your warp

$$
A = {{ A | tex }} \qquad \lambda_1 = {{ sh.l1 }} \qquad \lambda_2 = {{ sh.l2 }}
$$

![Your warp on squared paper: a letter before (dashed) and after (purple). Squared paper does not show which directions stay.](figure:your_warp)

## Task

1. Find an eigenvector $v_1$ for the eigenvalue $\lambda_1 = {{ sh.l1 }}$.
2. Find an eigenvector $v_2$ for the eigenvalue $\lambda_2 = {{ sh.l2 }}$.

## What to submit

Two entries for each eigenvector, the first coordinate in the top box.

Any arrow on the right line passes, except the zero vector: $(5, -1)$, $(-10, 2)$ and $(1, -\tfrac15)$ would all be the same answer.

<!-- hints -->
The rows of $A - \lambda_1 I$, as equations for $v_1$?

<!-- hint -->
Does the second equation say anything new?
<!-- /hints -->
