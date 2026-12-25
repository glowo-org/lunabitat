---
title: Almost the same way
kind: answer
fields: [X, Xcut]
label_X: "The point $A^+ b$ for the readings that came, $b = {{ k4.b | tex }}$: $x$ in the top box, $y$ in the bottom box"
label_Xcut: "The cut answer $V\,\Sigma^+_{\text{cut}}\,U^\top b$, with 0 in the place of $\frac{1}{\sigma_2}$: $x$ in the top box, $y$ in the bottom box"
---
Two cameras look at your point from above. They stand close together: their lines of sight are only ${{ k4.angle }}°$ apart. Here is their matrix, already taken apart by the SVD:

$$
A = {{ k4.A | tex }} = U\,\Sigma\,V^\top
$$

$$
U = \tfrac15 {{ U5 | tex }} \qquad \Sigma = \begin{bmatrix} 5 & 0 \\ 0 & \tfrac{1}{10} \end{bmatrix} \qquad V = \tfrac15 {{ V5 | tex }}
$$

This time you know the truth. The point is at $X_0 = ({{ k4.X0 | join(',\\ ') }})$, and exact cameras would read $b_0 = A X_0 = ({{ k4.b0 | join(',\\ ') }})$.

![Your two cameras, with the lines of the exact readings $b_0$ (camera 1 blue, camera 2 orange). They cross at $X_0$, at a thin angle.](figure:close_cameras)

But camera 1 read ${{ k4.off[0] }}$ {{ k4.way[0] }} and camera 2 read ${{ k4.off[1] }}$ {{ k4.way[1] }}. The readings that came are

$$
b = {{ k4.b | tex }}
$$

The pseudo-inverse gives one answer, $A^+ b$, as in the last step. There is a second way to answer. $\sigma_2$ is very small beside $\sigma_1$, so you can decide not to trust it, and **cut** it: treat it as 0, and write 0 in the place of $\frac{1}{\sigma_2}$. Call the result $\Sigma^+_{\text{cut}}$.

## What to submit

Both answers are for the readings that came, $b$, not for $b_0$.

- The point $A^+ b$: $x$ in the top box, $y$ in the bottom box.
- The cut answer, $V\,\Sigma^+_{\text{cut}}\,U^\top b$, in the same order.

Each number is whole or has one digit after the point.

<!-- hints -->
What does $U^\top$ make of $b$?
<!-- /hints -->
