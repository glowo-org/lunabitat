---
title: "A quadratic form: the error of a shift"
kind: answer
skills: [quadratic-forms]
fields: [N, Emin, half]
label_N: "The symmetric matrix $N$ with $E(d) = d^\top N\, d$, for $E(1, 0) = {{ E10 }}$, $E(0, 1) = {{ E01 }}$ and $E(1, 1) = {{ E11 }}$"
label_Emin: "The smallest error $E(d)$ over all shifts $d$ of length 1"
label_half: "The two half-axes of the ellipse $E(d) = {{ k }}$: the long one in the top box, the short one in the bottom box. Type a root as `sqrt(11)`"
---
Many frames later the patch looks different, so its structure tensor is a new matrix $N$. The tracker looks for the patch again, by trying shifts. A shift $d = (u, v)$ moves it $u$ pixels to the right and $v$ pixels down, and the **matching error** $E(d)$ says how badly the shifted patch fits. For small shifts it is a quadratic form with the symmetric matrix $N$:

$$
E(d) = d^\top N\, d
$$

The tracker measured three shifts:

$$
E(1, 0) = {{ E10 }} \qquad E(0, 1) = {{ E01 }} \qquad E(1, 1) = {{ E11 }}
$$

![The plane of shifts, with $v$ pointing down. Each dot is a shift, with the error there.](figure:three_shifts)

## What to submit

- The matrix $N$: two rows of two boxes.
- The smallest error $E(d)$ over all shifts $d$ of length 1.
- The two **half-axes** of the ellipse $E(d) = {{ k }}$, the distances from the origin to its farthest and to its nearest point: the long one in the top box, the short one in the bottom box. Type a root as it is, for example `sqrt(11)`.
