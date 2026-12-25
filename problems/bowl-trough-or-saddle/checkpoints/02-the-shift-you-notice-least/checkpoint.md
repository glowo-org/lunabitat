---
title: The shift you notice least
kind: answer
fields: [Emin, Emax, dmin]
label_Emin: "The smallest error $E(d) = d^\top M\, d$ over all shifts $d$ of length 1, for $M = {{ M | tex }}$"
label_Emax: "The largest error $E(d)$ over all shifts $d$ of length 1"
label_dmin: "A shift $d$ of length 1 with the smallest error: $u$ in the top box, $v$ in the bottom box"
up_to_dmin: sign
---
Slide the window by exactly one pixel, in any direction you like. Every direction has its own error. The direction with the smallest error is the weak side of the window: a shift that way is noticed least, and that is where the tracker loses its place first.

A shift of length 1 is a **unit shift**: $u^2 + v^2 = 1$. Your form is the one of checkpoint 1:

$$
M = {{ M | tex }} \qquad E(d) = {{ sh.form }}
$$

![Every point of the dashed circle is a unit shift. You know the error at two of them, the two that were measured.](figure:unit_shifts)

The cross term keeps you from seeing where on the circle the error is small. But the cross term comes from the axes $u$ and $v$, not from the surface: measured along other axes, the same surface has another formula. $M$ brings two axes of its own, its unit eigenvectors $q_1$ and $q_2$, at a right angle to each other. Every shift is a step along one and a step along the other:

$$
d = s\,q_1 + t\,q_2
$$

## Task

Over all unit shifts $d$, find

1. the smallest error $E(d)$,
2. the largest error $E(d)$,
3. a unit shift with the smallest error.

## What to submit

- The smallest and the largest error: one number each.
- The shift: $u$ in the top box and $v$ in the bottom box. It must have length 1. Its opposite has the same error, and passes too.

Type a root as it is: $\tfrac{3}{\sqrt{34}}$ is `3/sqrt(34)`.

<!-- hints -->
What is $E$ in terms of $s$ and $t$?

<!-- hint -->
What does length 1 ask of $s$ and $t$?
<!-- /hints -->
