---
title: "Power iteration: two steps towards the largest eigenvalue"
kind: answer
skills: [power-iteration]
fields: [z2, rq]
up_to_z2: scale
label_z2: "$z_2$, the vector after two steps of power iteration on $M = {{ M | tex }}$ from $z_0 = (1, 0)$, or any multiple of it: its $x$ entry in the top box"
label_rq: "The Rayleigh quotient $r(z_2) = \dfrac{z_2 \cdot M z_2}{z_2 \cdot z_2}$ of that vector: one number; it may be an expression, such as (5*7 + 2*3)/(5^2 + 2^2)"
---
Take the $M$ of checkpoint 3 again:

$$
M = {{ M | tex }}
$$

Do two steps of **power iteration** on it, starting from $z_0 = (1, 0)$. Call the results $z_1$ and $z_2$.

![Your $z_0$ and the direction of $z_1$, the vector after one step. Both arrows are drawn with the length 1.](figure:first_step)

The **Rayleigh quotient** of a vector $z$, not the zero vector, is the number

$$
r(z) = \frac{z \cdot Mz}{z \cdot z}
$$

## What to submit

- $z_2$, the vector after two steps, or any multiple of it: its $x$ entry in the top box.
- $r(z_2)$, exact. The form does the arithmetic of an expression such as `(5*7 + 2*3)/(5^2 + 2^2)`. The largest eigenvalue of $M$ is another number, and does not pass.
