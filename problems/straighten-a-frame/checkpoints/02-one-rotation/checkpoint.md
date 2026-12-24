---
title: Two vectors, one rotation
kind: answer
fields: [R]
label_R: "The rotation $R$ with the columns $q_1$, $q_2$ and $q_1 \times q_2$, made from $a_1 = {{ space.a1 | tex }}$ and $a_2 = {{ space.a2 | tex }}$: three rows of three boxes, entry by entry as you would write it on paper, a fraction as it is, for example 5/11"
---
The last layer of a pose network has put out six numbers. The first three are the arrow $a_1$, and the last three are the arrow $a_2$:

$$
a_1 = {{ space.a1 | tex }} \qquad a_2 = {{ space.a2 | tex }}
$$

![Your $a_1$ (blue) and $a_2$ (orange) in space. The dashed lines join each tip to the floor, the plane $z = 0$.](figure:your_six)

Your job is the last step, which turns the six numbers into a rotation.

## Three columns

The three moves use only dot products and lengths, so they work in space as they do in the plane. They give $q_1$ and $q_2$, the first two columns.

The third column must have length 1 and stand at a right angle to both. Only two arrows do that, one opposite to the other. A rotation takes the cross product of the first two columns, in that order:

$$
R = \begin{bmatrix} q_1 & q_2 & q_1 \times q_2 \end{bmatrix}
$$

## What to submit

The matrix $R$: three rows of three boxes, entry by entry as you would write it on paper. Every entry must be exact, and each one is a fraction.

## Note

- Making $a_2$ a unit vector is not enough: it would still not be at a right angle to $q_1$.
- You can test your matrix before you send it, with $R^\top R = I$.
