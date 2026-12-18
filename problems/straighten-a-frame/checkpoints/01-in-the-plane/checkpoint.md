---
title: In the plane first
kind: answer
fields: [q1, u2, q2]
label_q1: "$q_1$, the vector of length 1 along $a_1 = {{ plane.a1 | tex }}$: its $x$ in the top box, its $y$ in the bottom box"
label_u2: "$u_2$, what is left of $a_2 = {{ plane.a2 | tex }}$ when its part along $q_1$ is taken away: its $x$ in the top box, its $y$ in the bottom box"
label_q2: "$q_2$, the vector of length 1 along $u_2$: its $x$ in the top box, its $y$ in the bottom box"
---
Space comes in the next checkpoint. The recipe is the same in the plane, and in the plane you can draw every step of it. So start there.

## Two arrows that are not a frame

You get two arrows, $a_1$ and $a_2$. They have some lengths, and there is some angle between them. You want two other arrows, $q_1$ and $q_2$: each of length 1, and at a right angle to each other. *The Transpose Leads Back* called such a pair **orthonormal**. In this problem we also call it a **frame**.

There are many frames. The recipe picks one of them by trusting $a_1$ most: $q_1$ keeps the direction of $a_1$.

## Three moves

![An example: $a_1 = (2, 0)$ and $a_2 = (3, 2)$. The purple bar in the middle picture is the part of $a_2$ along $q_1$, and the green arrow $u_2$ is what is left of $a_2$.](figure:three_moves)

Look at the three pictures from left to right.

**Move 1: cut the first arrow to length 1.**

$$
q_1 = \frac{a_1}{\lVert a_1 \rVert}
$$

In the example $\lVert a_1 \rVert = 2$, so $q_1 = (1, 0)$.

**Move 2: take away from the second arrow its part along $q_1$.** In *Along the Line and Away from It* you split a vector into two pieces: the piece along a direction, and the piece at a right angle to it. Split $a_2$ like that, with the direction $q_1$. The piece along $q_1$ is $(q_1 \cdot a_2)\,q_1$. Take it away, and call what is left $u_2$:

$$
u_2 = a_2 - (q_1 \cdot a_2)\, q_1
$$

$u_2$ stands at a right angle to $q_1$. In the example $q_1 \cdot a_2 = 3$, the piece along $q_1$ is $(3, 0)$, and $u_2 = (3, 2) - (3, 0) = (0, 2)$.

**Move 3: cut what is left to length 1.**

$$
q_2 = \frac{u_2}{\lVert u_2 \rVert}
$$

In the example $\lVert u_2 \rVert = 2$, so $q_2 = (0, 1)$.

These three moves are the **Gram–Schmidt process** for two vectors.

In the example $a_1$ lies on the $x$ axis, so the frame is the two axes, and you could have guessed it. Your $a_1$ is tilted.

## Your arrows

$$
a_1 = {{ plane.a1 | tex }} \qquad a_2 = {{ plane.a2 | tex }}
$$

![Your $a_1$ (blue) and $a_2$ (orange).](figure:your_plane)

## What to submit

- $q_1$: its $x$ in the top box, its $y$ in the bottom box.
- $u_2$, what is left of $a_2$ after move 2.
- $q_2$.

All three must be exact. Every entry is a whole number or a fraction. Type a fraction as it is, for example `5/11`.

## Note

- Do the moves in this order. Move 2 uses $q_1$, which has length 1, and not $a_1$.
- You can check a frame before you send it: $q_1 \cdot q_1 = 1$, $q_2 \cdot q_2 = 1$ and $q_1 \cdot q_2 = 0$.
