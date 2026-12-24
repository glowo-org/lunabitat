---
title: One direction too many
kind: answer
fields: [dep, recipe]
label_dep: "The numbers $\alpha$ and $\beta$ with $b_3 = \alpha\,b_1 + \beta\,b_2$, for $b_1 = {{ b1 | tex }}$, $b_2 = {{ b2 | tex }}$ and $b_3 = {{ b3 | tex }}$: $\alpha$ in the top box, $\beta$ in the bottom box"
label_recipe: "The recipe $(r_1, r_2, r_3)$ with $q - o = r_1\,b_1 + r_2\,b_2 + r_3\,b_3$ and $r_3 = {{ t }}$, for $o = ({{ o | join(', ') }})$ and $q = ({{ q | join(', ') }})$: $r_1$ in the top box, $r_2$ in the middle, $r_3$ in the bottom box"
---
Nothing stops you from naming a third step, $b_3$. On the example board of checkpoint 1, take $b_3 = (-2, 5)$. One step along $b_1$ and two steps along $b_2$ lead to the same corner as one step along $b_3$:

$$
b_3 = b_1 + 2\,b_2 \qquad \text{or} \qquad b_1 + 2\,b_2 - b_3 = 0
$$

![The example board. One step along $b_1$, two steps along $b_2$, then one step backwards along $b_3$: the walk is back at $o$.](figure:example_loop)

The second form is a walk that ends where it started: a loop. Vectors that allow a loop are **linearly dependent**: some combination of them gives the zero vector, and not all of its coefficients are 0. If only the combination with all coefficients 0 gives the zero vector, they are **linearly independent**.

A **recipe** for a pixel $q$ is a walk that may use all three steps: numbers $r_1$, $r_2$, $r_3$ with

$$
q - o = r_1\,b_1 + r_2\,b_2 + r_3\,b_3
$$

The coordinates of checkpoint 1 are one recipe, with $r_3 = 0$. Because of the loop, it is not the only one.

## Task

Your board of checkpoint 1, with a third step:

$$
o = ({{ o | join(', ') }}) \qquad b_1 = {{ b1 | tex }} \qquad b_2 = {{ b2 | tex }} \qquad b_3 = {{ b3 | tex }}
$$

The pixel is again $q = ({{ q | join(', ') }})$, with the coordinates $c = ({{ k1.c | join(', ') }})$ in the basis $b_1$, $b_2$.

![Your board with its three steps, and the pixel $q$.](figure:your_three)

1. Write the third step with the first two: find $\alpha$ and $\beta$ with $b_3 = \alpha\,b_1 + \beta\,b_2$.
2. Find the recipe for $q$ that takes exactly {{ t | abs }} {{ 'step' if t | abs == 1 else 'steps' }} {{ 'backwards ' if t < 0 else '' }}along $b_3$: the one with $r_3 = {{ t }}$.

## What to submit

- $\alpha$ in the top box and $\beta$ in the bottom box.
- The recipe: $r_1$ in the top box, $r_2$ in the middle and $r_3 = {{ t }}$ in the bottom box. Type $r_3$ too, although it is given.

Type a fraction as it is, for example `7/3`.

<!-- hints -->
Start from $c$: what do the $b_3$ steps replace?
<!-- /hints -->
