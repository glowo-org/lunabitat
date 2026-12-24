---
title: The two directions of a window
kind: answer
fields: [lams, q1, q2]
up_to_lams: order
up_to_q1: sign
up_to_q2: sign
label_lams: "The two eigenvalues of $M = {{ M | tex }}$, in any order"
label_q1: "$q_1$: a unit eigenvector of the **larger** eigenvalue of $M$, its $x$ entry at the top. Type a root as `4/sqrt(17)`"
label_q2: "$q_2$: a unit eigenvector of the **smaller** eigenvalue of $M$, its $x$ entry at the top"
---
Here is your window: three pixels, each with its gradient.

![Your window. Each pixel is shaded the way its brightness grows, and the arrow is its gradient $(I_x, I_y)$, with $y$ down.](figure:your_window)

With one gradient per row, the gradients are the table $G$, and $M = G^\top G$ is the structure tensor of the window:

$$
G = {{ G | tex }} \qquad M = G^\top G = {{ M | tex }}
$$

$M$ is symmetric: the entry above its diagonal equals the entry below it. Now read $M$ as a map of the plane, and find the directions that it only stretches: its eigenvalues and its eigenvectors.

One thing is new here. An eigenvector may have any length, because every multiple of it (except 0) is an eigenvector of the same eigenvalue. This time the length is fixed: you give **unit** eigenvectors, of length 1. To get one, divide an eigenvector by its length:

$$
\begin{bmatrix} 3 \\ 4 \end{bmatrix} \text{ has the length } \sqrt{3^2 + 4^2} = 5, \quad \text{so} \quad \begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix} \text{ is a unit vector along it.}
$$

$(-\tfrac35, -\tfrac45)$ is one too. It points the other way, and both signs pass.

## What to submit

- The two eigenvalues of $M$, in any order.
- $q_1$: a unit eigenvector of the **larger** eigenvalue.
- $q_2$: a unit eigenvector of the **smaller** eigenvalue.

Each vector has its $x$ entry at the top and its $y$ entry below, and either of its two signs passes. Type an entry with a square root as it is, for example `4/sqrt(17)` or `-1/sqrt(17)`. A decimal passes too, when it is right to four digits after the point.
