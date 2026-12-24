---
title: The factors
kind: answer
fields: [poly, lams]
label_poly: "The numbers $p$ and $q$ in $\det(A - \lambda I) = \lambda^2 + p\,\lambda + q$, for $A = {{ A | tex }}$: $p$ in the top box, $q$ in the bottom box"
label_lams: "The two eigenvalues of $A$, in either order"
up_to_lams: order
---
An eigenvector is a nonzero arrow $v$ with $Av = \lambda\,v$. Take everything to one side: $Av - \lambda v = 0$. Since $\lambda v$ is the same as $(\lambda I)\,v$, with $I$ the identity matrix, this is

$$
(A - \lambda I)\,v = 0
$$

Here $A - \lambda I$ is $A$ with $\lambda$ subtracted from its two diagonal entries. This matrix sends a nonzero arrow to zero. So it presses the plane flat, and a matrix does that exactly when its determinant is 0.

![The map $E$ of the opening picture, with a trial number $\lambda$ subtracted from its diagonal. Dashed: a letter before; purple: what $E - \lambda I$ makes of it.](figure:pressed_flat)

So the eigenvalues of $A$ are the numbers $\lambda$ with $\det(A - \lambda I) = 0$. For a 2x2 matrix this determinant is a polynomial of degree 2 in $\lambda$, the **characteristic polynomial** of $A$:

$$
\det(A - \lambda I) = \lambda^2 + p\,\lambda + q
$$

## Your matrix

The warp of checkpoint 1:

$$
A = {{ A | tex }}
$$

## Task

1. Work out $\det(A - \lambda I)$ and give the numbers $p$ and $q$.
2. Give the two eigenvalues of $A$.

## What to submit

- $p$ in the top box and $q$ in the bottom box.
- The two eigenvalues, in either order.

All four are whole numbers and must be exact.

## Note

One of the two eigenvalues is the factor that you found in checkpoint 1.
