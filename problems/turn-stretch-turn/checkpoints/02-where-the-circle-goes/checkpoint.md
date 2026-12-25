---
title: Where the circle goes
kind: answer
fields: [v1, v2, a1, a2]
up_to_v1: sign
up_to_v2: sign
up_to_a1: sign
up_to_a2: sign
label_v1: "$v_1$: a unit vector that $A = {{ A | tex }}$ stretches most, its $x$ entry at the top. Type a root as `3/sqrt(17)`"
label_v2: "$v_2$: a unit vector that $A$ stretches least"
label_a1: "$A v_1$: the long half-axis of the ellipse"
label_a2: "$A v_2$: the short half-axis of the ellipse"
---
The warp is still yours, with what you found:

$$
A = {{ A | tex }} \qquad G = A^\top A = {{ w_G | tex }} \qquad \sigma_1 = {{ w_s1 }}, \quad \sigma_2 = {{ w_s2 }}
$$

Somewhere on the unit circle is a step that $A$ stretches by ${{ w_s1 }}$, the most there is. Somewhere else is a step that it stretches by ${{ w_s2 }}$, the least.

![Left: twelve steps of length 1, with $e_1$ (blue) and $e_2$ (orange) among them. Right: where your $A$ sends each of them. The two parts are not drawn to the same scale.](figure:unit_steps)

The whole unit circle lands on the ellipse on the right. An ellipse has two **half-axes**: the arrow from its centre to a point that is furthest from the centre, and the arrow to a point that is nearest. So the long half-axis is where the step that is stretched most lands, and the short half-axis is where the step that is stretched least lands.

## Task

1. Find a unit vector $v_1$ that $A$ stretches most, and a unit vector $v_2$ that $A$ stretches least.
2. Compute the two half-axes of the ellipse, $A v_1$ and $A v_2$.

## What to submit

Four vectors, each with its $x$ entry in the top box and its $y$ entry in the bottom box:

- $v_1$ and $v_2$, both of length 1;
- $A v_1$ and $A v_2$, as long as they come out.

Each of the four may point either way: both ends of a diameter are stretched alike, so either sign passes, for each vector on its own. Type an entry with a square root as it is, for example `3/sqrt(17)` or `-5/sqrt(17)`.

<!-- hints -->
*Bowl, Trough or Saddle*: which unit shifts cost most and least?
<!-- /hints -->
