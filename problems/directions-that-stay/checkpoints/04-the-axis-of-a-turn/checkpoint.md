---
title: The axis of a turn
kind: answer
fields: [axis, cos]
label_axis: "A vector along the axis of the turn $R = \tfrac{1}{ {{ den }} } {{ N | tex }}$: any arrow on the axis, except the zero vector"
label_cos: "$\cos\theta$ for the angle $\theta$ of that turn: one number, a fraction as 3/4"
up_to_axis: scale
---
Between two frames a camera turns. The turn is a rotation matrix $R$ with three rows and three columns: an arrow $x$ of space becomes $Rx$, and the columns of $R$ are the places where the unit arrows $e_1$, $e_2$ and $e_3$ land.

Nine numbers are a lot for one turn. There is a shorter way to say it: space turns about one line, the **axis**, by one angle. OpenCV keeps a turn in that form as well, and `cv2.Rodrigues` converts between the two.

The axis is the line that the turn leaves in place. Every arrow $v$ on it stays exactly where it is, $Rv = v$. So it is an eigenvector of $R$ with the eigenvalue 1.

## Your turn

$$
R = \frac{1}{ {{ den }} } {{ N | tex }}
$$

![Dashed: the unit arrows $e_1$, $e_2$ and $e_3$. In colour: $Re_1$, $Re_2$ and $Re_3$, where your turn sends them. These are the three columns of $R$.](figure:your_turn)

For the angle, one fact helps. The **trace** of a square matrix is the sum of its diagonal entries, and it does not depend on the basis. Write the same map in another basis, as in *Same Map, Other Axes*: its matrix has other entries, but the same trace.

## Task

1. Find a vector along the axis of your turn.
2. Find $\cos\theta$, where $\theta$ is the angle by which space turns about that axis.

## What to submit

- The axis: three entries, the first coordinate in the top box. Any arrow on the axis passes, in either sense, except the zero vector.
- $\cos\theta$: one number, exact. Type a fraction as `3/4`.

<!-- hints -->
A turn by $\theta$ about $e_3$: what is its trace?
<!-- /hints -->
