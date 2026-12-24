---
title: Two layers
kind: answer
fields: [L1, L2]
label_L1: "$L_1 = \lambda_1\, q_1 q_1^\top$, the layer of the larger eigenvalue of $M = {{ M | tex }}$, entry by entry"
label_L2: "$L_2 = \lambda_2\, q_2 q_2^\top$, the layer of the smaller eigenvalue of $M$, entry by entry"
---
You know what $M$ does along two directions. It stretches $q_1$ by $\lambda_1$, and $q_2$ by $\lambda_2$:

$$
\lambda_1 = {{ lam1 }}: \quad q_1 = {{ q1_tex }} \qquad\qquad \lambda_2 = {{ lam2 }}: \quad q_2 = {{ q2_tex }}
$$

![Your $q_1$ (blue) and $q_2$ (orange): two unit vectors at a right angle. The dashed circle has the radius 1.](figure:your_directions)

How much of $M$ comes from one direction alone? To see it, build a matrix from that direction. The tool is a column times a row, in this order.

**The outer product.** A row times a column, $q^\top q$, is one number: the dot product $q \cdot q$. A column times a row, $q\,q^\top$, is a matrix. Its entry in row $i$ and column $j$ is $q_i\,q_j$:

$$
q = \begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix}: \qquad q\,q^\top = \begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix} \begin{bmatrix} 3/5 & 4/5 \end{bmatrix} = \begin{bmatrix} 9/25 & 12/25 \\ 12/25 & 16/25 \end{bmatrix}
$$

A **layer** of $M$ is the outer product of a unit eigenvector with itself, times its eigenvalue. $M$ has two:

$$
L_1 = \lambda_1\, q_1 q_1^\top \qquad\qquad L_2 = \lambda_2\, q_2 q_2^\top
$$

## What to submit

$L_1$ and $L_2$, each as two rows of two boxes. No square root is left in them: every entry is a whole number or a fraction, and a fraction is typed as `7/3`.
