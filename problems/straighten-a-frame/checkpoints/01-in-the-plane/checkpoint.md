---
title: In the plane first
kind: answer
fields: [q1, u2, q2]
label_q1: "$q_1$, the vector of length 1 along $a_1 = {{ plane.a1 | tex }}$: its $x$ in the top box, its $y$ in the bottom box"
label_u2: "$u_2$, what is left of $a_2 = {{ plane.a2 | tex }}$ when its part along $q_1$ is taken away: its $x$ in the top box, its $y$ in the bottom box"
label_q2: "$q_2$, the vector of length 1 along $u_2$: its $x$ in the top box, its $y$ in the bottom box"
---
The recipe is the same in the plane as in space, and in the plane you can draw every step of it. So start there.

You get two arrows, $a_1$ and $a_2$. The recipe makes a **frame** out of them: two arrows $q_1$ and $q_2$ of length 1, at a right angle to each other. There are many frames. The recipe trusts $a_1$ most: $q_1$ keeps the direction of $a_1$.

## Three moves

**Move 1: cut the first arrow to length 1.**

$$
q_1 = \frac{a_1}{\lVert a_1 \rVert}
$$

**Move 2: take away from the second arrow its part along $q_1$.** What is left, $u_2$, stands at a right angle to $q_1$.

$$
u_2 = a_2 - (q_1 \cdot a_2)\, q_1
$$

**Move 3: cut what is left to length 1.**

$$
q_2 = \frac{u_2}{\lVert u_2 \rVert}
$$

![An example: $a_1 = (2, 0)$ and $a_2 = (3, 2)$. The part of $a_2$ along $q_1$ is $(3, 0)$ (purple), and what is left is $u_2 = (0, 2)$ (green).](figure:three_moves)

These three moves are the Gram–Schmidt process for two vectors.

## Your arrows

$$
a_1 = {{ plane.a1 | tex }} \qquad a_2 = {{ plane.a2 | tex }}
$$

![Your $a_1$ (blue) and $a_2$ (orange).](figure:your_plane)

## What to submit

- $q_1$: its $x$ in the top box, its $y$ in the bottom box.
- $u_2$, what is left of $a_2$ after move 2.
- $q_2$.

All three must be exact.

## Note

- Move 2 uses $q_1$, which has length 1, and not $a_1$.
- You can check a frame before you send it: $q_1 \cdot q_1 = 1$, $q_2 \cdot q_2 = 1$ and $q_1 \cdot q_2 = 0$.
