---
title: "Low rank: the nearest edge"
kind: answer
skills: [low-rank-approximation]
fields: [A1, kept]
label_A1: "$A_1$: the matrix of rank 1 with the smallest $\lVert A - A_1 \rVert_F$ for $A = {{ A | tex }}$, entry by entry: three rows of two. Type a fraction as `11/17`"
label_kept: "$\lVert A_1 \rVert_F^2 \,/\, \lVert A \rVert_F^2$: the sum of the six squared entries of $A_1$ divided by that of $A$, a number between 0 and 1"
---
On a straight edge all the gradients of a window lie on one line through the origin. The matrix of such a window has **rank 1**: every row is a multiple of one row. Your first window is not like that:

$$
A = {{ A | tex }}
$$

![Your three gradients from one point. The number at a tip is the number of the pixel.](figure:gradients_a)

The **Frobenius norm** $\lVert M \rVert_F$ of a matrix is the root of the sum of the squares of its entries, and the distance between two matrices is the Frobenius norm of their difference.

## What to submit

- $A_1$: the matrix of rank 1 that is nearest to $A$. Three rows of two.
- $\lVert A_1 \rVert_F^2 \,/\, \lVert A \rVert_F^2$: the share of your window that this edge keeps. One number.
