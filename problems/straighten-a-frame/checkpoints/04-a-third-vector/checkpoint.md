---
title: A third vector
kind: answer
fields: [col, q3]
label_col: "The third column of $T$, for $a_3 = {{ space.a3 | tex }}$: from top to bottom $q_1 \cdot a_3$, $q_2 \cdot a_3$, and the length of what is left of $a_3$"
label_q3: "$q_3$, the third vector that Gram–Schmidt makes from $a_1$, $a_2$, $a_3$: its three entries from top to bottom, a fraction as it is, for example 5/11"
---
Some pose networks put out nine numbers: a whole matrix with three columns. Suppose that yours did. Its first two columns are your $a_1$ and $a_2$, and its third column is

$$
a_3 = {{ space.a3 | tex }}
$$

![Your $a_1$, $a_2$ and the third arrow $a_3$ (teal). The gray patch is a piece of the plane of $a_1$ and $a_2$.](figure:your_third)

Now Gram–Schmidt can make a third column too.

## The moves go on

Every new arrow is treated in the same way. It loses its part along each $q$ that is already there, and what is left is cut to length 1:

$$
u_3 = a_3 - (q_1 \cdot a_3)\, q_1 - (q_2 \cdot a_3)\, q_2 \qquad q_3 = \frac{u_3}{\lVert u_3 \rVert}
$$

Read backwards, this is the recipe of $a_3$ in the frame:

$$
a_3 = (q_1 \cdot a_3)\, q_1 + (q_2 \cdot a_3)\, q_2 + \lVert u_3 \rVert\, q_3
$$

Its three numbers are a third column for $T$, which now has three rows and three columns.

## Your frame so far

$$
q_1 = {{ k2.q1 | tex }} \qquad q_2 = {{ k2.q2 | tex }}
$$

## What to submit

- The third column of $T$, from top to bottom: $q_1 \cdot a_3$, $q_2 \cdot a_3$, and the length of $u_3$.
- $q_3$, as the moves above make it: its three entries from top to bottom.

Both must be exact.

## Note

The second part is taken along $q_2$, not along $a_2$: $a_2$ is not at a right angle to $q_1$, and the two parts would overlap.
