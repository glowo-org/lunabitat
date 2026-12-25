---
title: "A symmetric matrix: the two directions of the patch"
kind: answer
skills: [spectral-theorem]
fields: [lams, q1, q2, L1]
up_to_lams: order
up_to_q1: sign
up_to_q2: sign
label_lams: "The two eigenvalues of $M = {{ M | tex }}$, in either order"
label_q1: "$q_1$: a unit eigenvector of the **larger** eigenvalue $\lambda_1$ of $M$, its $x$ entry in the top box. Type a root as `5/sqrt(41)`"
label_q2: "$q_2$: a unit eigenvector of the **smaller** eigenvalue $\lambda_2$ of $M$, its $x$ entry in the top box"
label_L1: "The layer $L_1 = \lambda_1\, q_1 q_1^\top$ of $M$, entry by entry"
---
Now the picture inside the patch. Three of its pixels each have a **gradient** $(I_x, I_y)$: how fast the brightness grows to the right, and how fast downwards. With one gradient per row they are the table $G$, and $M = G^\top G$ is the **structure tensor** of the patch:

$$
G = {{ G | tex }} \qquad M = G^\top G = {{ M | tex }}
$$

![Your three pixels. Each is shaded the way its brightness grows, the arrow is its gradient, and the two numbers under it are $(I_x, I_y)$.](figure:your_pixels)

## What to submit

- The two eigenvalues of $M$, in either order.
- $q_1$, a **unit** eigenvector of the larger eigenvalue $\lambda_1$, and $q_2$, a unit eigenvector of the smaller one: the $x$ entry in the top box. Either of the two signs passes. Type a root as it is, for example `5/sqrt(41)`.
- The **layer** $L_1 = \lambda_1\, q_1 q_1^\top$ of $M$, where $q_1 q_1^\top$ is a column times a row: two rows of two boxes.
