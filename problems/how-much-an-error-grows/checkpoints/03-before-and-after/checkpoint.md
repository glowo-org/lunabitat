---
title: Before and after normalising
kind: answer
fields: [k_raw, k_centred, xn]
label_k_raw: "$\kappa$ of the raw matrix, with the rows $(x_i,\ 1)$ for $x = {{ xs | join(',\\ ') }}$: a decimal with at least six digits, or an expression with `sqrt(...)`"
label_k_centred: "$\kappa$ after centring only: the matrix with the rows $(x_i - t,\ 1)$"
label_xn: "The normalised numbers $x_i' = (x_i - t) / s$, with the $s$ that brings $\kappa$ to exactly 1: $x_1'$ in the top box, then $x_2'$, then $x_3'$"
---
An edge runs through a photo, and a detector found three points of it:

$$
P_1 = {{ k3.points[0] }} \qquad P_2 = {{ k3.points[1] }} \qquad P_3 = {{ k3.points[2] }}
$$

$x$ counts pixels to the right and $y$ counts pixels **down**, both from the top left corner of the image.

![Left: the whole image, {{ k3.width }} pixels wide and {{ k3.height }} high, with your three points inside the small square. Right: that square enlarged, one dark cell for each point.](figure:edge_points)

You want the line $y = m x + q$ that fits them best. Each point gives one equation, $m x_i + q = y_i$, as each camera gave one before:

$$
\begin{bmatrix} x_1 & 1 \\ x_2 & 1 \\ x_3 & 1 \end{bmatrix} \begin{bmatrix} m \\ q \end{bmatrix} = \begin{bmatrix} y_1 \\ y_2 \\ y_3 \end{bmatrix}
$$

The matrix $A$ on the left has three rows now, and least squares finds $m$ and $q$. Its singular values are still the square roots of the eigenvalues of $A^\top A$, and its condition number is still $\sigma_1 / \sigma_2$. A line fit takes the errors to be in the $y_i$: they stand on the right, where the readings stood. The matrix is made of the $x_i$, and the fit takes those as exact.

Careful code does not solve with these numbers. It first **normalises** the $x_i$: it describes the same three points with other numbers.

1. **Centre**: subtract the mean $t$ of the three $x_i$ from each of them.
2. **Scale**: divide what is left by one number $s > 0$.

The new numbers are $x_i' = (x_i - t) / s$, and the matrix gets the rows $(x_i',\ 1)$.

## What to submit

- $\kappa$ of the raw matrix, with the rows $(x_i,\ 1)$. It is large and not a round number: type a decimal with at least six digits, or an expression with `sqrt(...)`. One of the two eigenvalues is tiny. If your calculator shows 0 for it, the calculator has run out of digits: find it in another way.
- $\kappa$ after centring only, that is with $s = 1$.
- The three normalised numbers $x_1'$, $x_2'$, $x_3'$, for the $s$ that brings $\kappa$ to exactly 1. They hold a root: type one as `-2/sqrt(11/3)`.

<!-- hints -->
What do the two eigenvalues multiply to?

<!-- hint -->
After centring, how long is each column?
<!-- /hints -->
