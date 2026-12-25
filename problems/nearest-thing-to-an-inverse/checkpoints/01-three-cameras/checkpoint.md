---
title: Three cameras
kind: answer
fields: [Ap, X]
label_Ap: "The pseudo-inverse $A^+$ of $A = {{ A | tex }}$, the matrix for which $A^+ b$ is the least-squares point for every $b$: two rows of three entries"
label_X: "The point $A^+ b$ for $b = {{ b | tex }}$: $x$ in the top box, $y$ in the bottom box"
---
Three cameras look at your point from above. Each row of $A$ is one camera, and $b$ holds the three readings:

$$
A = {{ A | tex }} \qquad b = {{ b | tex }}
$$

![Your three cameras: camera 1 is blue, camera 2 orange, camera 3 teal. Each line holds the points that its camera would read as it did. The mark at one end shows the side the camera stands on.](figure:three_cameras)

Three equations for two unknowns, and every reading carries a little noise: the three lines do not pass through one point. So no point gives these readings. You take the point that comes nearest to giving them, the least-squares point. It solves the normal equations:

$$
A^\top A\,X = A^\top b
$$

Your cameras look in three different directions, so this has one solution for every $b$. One matrix gives it, the same for every $b$: the **pseudo-inverse** of $A$, written $A^+$ and read "A plus". For a matrix with independent columns, such as yours, it is the matrix for which $A^+ b$ is the least-squares point, whatever $b$ is.

## What to submit

- $A^+$: two rows of three entries. Most entries are fractions: type one as `5/11`.
- The point $A^+ b$: $x$ in the top box, $y$ in the bottom box.

<!-- hints -->
What stands in front of $b$, once $X$ is alone?

<!-- hint -->
What undoes the matrix in front of $X$?
<!-- /hints -->
