---
title: A small error
kind: answer
fields: [dX, rel, kappa, k_normal]
label_dX: "The change of the point, $\delta X$: the point computed from $b + \delta b = {{ k1.came | tex }}$ minus the point computed from $b = {{ b | tex }}$, for $A = {{ A | tex }}$. $x$ in the top box, $y$ in the bottom box"
label_rel: "The two relative errors: $\lVert \delta b \rVert / \lVert b \rVert$ of the readings in the top box, $\lVert \delta X \rVert / \lVert X \rVert$ of the point in the bottom box"
label_kappa: "The condition number $\kappa(A) = \sigma_1 / \sigma_2$ of $A = {{ A | tex }}$"
label_k_normal: "The condition number of $A^\top A$, for the same $A$"
---
Two cameras look at your point from above, and their zooms differ. Each row of $A$ is one camera. Exact cameras would read $b$ for your point:

$$
A = {{ A | tex }} \qquad b = {{ b | tex }}
$$

![Your two cameras: camera 1 is blue, camera 2 orange. Each line holds the points that its camera reads as $b$ says. The mark at one end shows the side the camera stands on.](figure:two_cameras)

But camera 1 read ${{ k1.off[0] }}$ {{ k1.way[0] }}, and camera 2 read ${{ k1.off[1] }}$ {{ k1.way[1] }}. Call this error $\delta b$. The readings that came are

$$
b + \delta b = {{ k1.came | tex }} \qquad \text{with} \qquad \delta b = {{ k1.db | tex }}
$$

Your point is $X = A^{-1} b$, where the two lines cross. From the readings that came you compute a point that is a little off: $X + \delta X$.

An error of 3 spoils a reading of 10, and hardly matters in a reading of 10 000. So compare each error with what it spoils. The **relative error** of the readings and that of the point are

$$
\frac{\lVert \delta b \rVert}{\lVert b \rVert} \qquad \text{and} \qquad \frac{\lVert \delta X \rVert}{\lVert X \rVert}
$$

These two belong to this one error. The matrix has a number of its own, which needs no readings at all. The **condition number** of $A$ is its largest singular value divided by its smallest:

$$
\kappa(A) = \frac{\sigma_1}{\sigma_2}
$$

## What to submit

- $\delta X$, the change of the point: $x$ in the top box, $y$ in the bottom box.
- The two relative errors: that of the readings in the top box, that of the point in the bottom box.
- $\kappa(A)$.
- $\kappa(A^\top A)$. With three cameras or more you would use least squares, and the normal equations hold $A^\top A$ in the place of $A$. So its condition number matters too.

Every answer is a whole number, a fraction or a decimal.

<!-- hints -->
For $\kappa(A^\top A)$: what does $A^\top A$ do to each $v_i$?
<!-- /hints -->
