---
title: Three cameras that look the same way
kind: answer
fields: [Ap, X, d]
up_to_d: scale
label_Ap: "The pseudo-inverse $A^+$ of $A = {{ S | tex }}$: two rows of three entries"
label_X: "The point $A^+ b$ for $b = {{ r | tex }}$: $x$ in the top box, $y$ in the bottom box"
label_d: "A direction $d$ of the scene, not the zero vector, that is at a right angle to $A^+ b$ whatever the readings $b$ are: $x$ in the top box, $y$ in the bottom box. Any length passes"
---
Back to the view from above, and to three cameras. This time they stand side by side and all look the same way. A camera with more zoom has a longer row: its reading changes faster from one line of sight to the next.

$$
A = {{ S | tex }} \qquad b = {{ r | tex }}
$$

![Your three cameras: camera 1 is blue, camera 2 orange, camera 3 teal. Each line holds the points that its camera would read as it did. The three lines are parallel.](figure:same_way)

Find the pseudo-inverse of this $A$, and the point it gives for your readings.

## The pseudo-inverse of any matrix

It comes from the SVD, $A = U\,\Sigma\,V^\top$. The matrix $A$ sends each $v_i$ to $\sigma_i u_i$. The pseudo-inverse leads back, wherever that is possible:

- for each singular value $\sigma_i$ that is not 0, $A^+$ sends $u_i$ to $\frac{1}{\sigma_i} v_i$;
- every vector at a right angle to all of these $u_i$ is sent to 0.

As a product this is $A^+ = V\,\Sigma^+ U^\top$. To get $\Sigma^+$ from $\Sigma$, transpose it and put $\frac{1}{\sigma_i}$ in the place of each $\sigma_i$ that is not 0. A 0 stays a 0. For example:

$$
\Sigma = \begin{bmatrix} 4 & 0 \\ 0 & 0 \\ 0 & 0 \end{bmatrix} \qquad \text{gives} \qquad \Sigma^+ = \begin{bmatrix} \tfrac14 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}
$$

## What to submit

- $A^+$: two rows of three entries. Every entry is a fraction, without a square root: type one as `3/70`.
- The point $A^+ b$: $x$ in the top box, $y$ in the bottom box.
- A direction $d$ of the scene that $A^+$ never answers with: a vector $d$, not the zero vector, with $d \cdot (A^+ b) = 0$ for every $b$. Any length and either sign pass.

<!-- hints -->
How many singular values of $A$ are not 0?

<!-- hint -->
$A$ is one column times one row.
<!-- /hints -->
