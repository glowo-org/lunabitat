---
title: Two vectors, one rotation
kind: answer
fields: [R]
label_R: "The rotation $R$ with the columns $q_1$, $q_2$ and $q_1 \times q_2$, made from $a_1 = {{ space.a1 | tex }}$ and $a_2 = {{ space.a2 | tex }}$: three rows of three boxes, entry by entry as you would write it on paper, a fraction as it is, for example 5/11"
---
## Six numbers

The last layer of a pose network has put out six numbers. The first three are the arrow $a_1$, and the last three are the arrow $a_2$:

$$
a_1 = {{ space.a1 | tex }} \qquad a_2 = {{ space.a2 | tex }}
$$

![Your $a_1$ (blue) and $a_2$ (orange) in space. The dashed lines join each tip to the floor, the plane $z = 0$, straight above or below it.](figure:your_six)

Nobody told the network that these should be unit vectors at a right angle, and they are not. Your job is the last step, which has no weights to learn: it turns the six numbers into a rotation.

## Two columns from three moves

The three moves of the plane use only dot products and lengths, and those work in space as they do in the plane:

$$
q_1 = \frac{a_1}{\lVert a_1 \rVert} \qquad u_2 = a_2 - (q_1 \cdot a_2)\, q_1 \qquad q_2 = \frac{u_2}{\lVert u_2 \rVert}
$$

They give two arrows of length 1 at a right angle. Both lie in the plane of $a_1$ and $a_2$.

## The third column

A rotation of space has three columns. The third one must have length 1 and stand at a right angle to the first two. *The Transpose Leads Back* found that only two arrows do that, some $v$ and its opposite $-v$, and that a rotation takes the cross product of the first two columns, in that order:

$$
R = \begin{bmatrix} q_1 & q_2 & q_1 \times q_2 \end{bmatrix}
$$

The cross product of two unit vectors at a right angle has length 1 already, so there is nothing left to cut.

## What to submit

The matrix $R$: three rows of three boxes, entry by entry as you would write it on paper. The columns are $q_1$, $q_2$ and $q_1 \times q_2$, from left to right.

Every entry must be exact. Each one is a fraction; type it as it is, for example `5/11`.

## Note

- $q_2$ comes from $u_2$, and $u_2$ from $q_1$. Making $a_2$ a unit vector is not enough: it would still not be at a right angle to $q_1$.
- You can test your matrix before you send it, with $R^\top R = I$: every column has length 1, and any two columns have the dot product 0.
