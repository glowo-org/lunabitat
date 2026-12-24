---
title: A frame, tested
kind: answer
fields: [G, R]
label_G: "$M^\top M$ for $M = {{ frame.M | tex }}$: two rows of two boxes, each entry exact, as a decimal such as 2.05"
label_R: "The rotation matrix $R$ whose first column is ${{ k1.r1 | tex }}$ and whose second column is ${{ k1.r2 | tex }}$, with a number to find in place of the question mark: all nine entries, entry by entry as you would write it on paper, a fraction as 2/{{ frame.den }}"
---
The columns $q_1$ and $q_2$ of a matrix $Q$ are **orthonormal** when each has length 1 and the two stand at a right angle. In dot products: $q_1 \cdot q_1 = 1$, $q_2 \cdot q_2 = 1$ and $q_1 \cdot q_2 = 0$. One product holds all of them, since each entry of $Q^\top Q$ is a column of $Q$ dotted with a column of $Q$:

$$
Q^\top Q = \begin{bmatrix} q_1 \cdot q_1 & q_1 \cdot q_2 \\ q_2 \cdot q_1 & q_2 \cdot q_2 \end{bmatrix}
$$

So the columns of a matrix are orthonormal exactly when

$$
Q^\top Q = I
$$

This holds for any number of columns. A square matrix that passes the test is called an **orthogonal matrix**. Every rotation is one.

## A rotation that has drifted

A tracker keeps the direction of a camera as a rotation matrix. Many times a second it multiplies that matrix by a small rotation, and each product is rounded. After many thousands of products the matrix is no longer exactly a rotation: it has **drifted**. It still looks like one, but the test finds the drift. Here is a matrix of the plane that was a rotation once. Its drift is much larger than a real one, so that you can see it:

$$
M = {{ frame.M | tex }}
$$

![The columns $m_1$ and $m_2$ of your $M$, and the circle of radius 1.](figure:your_drift)

## A rotation with holes

The test also ties the entries of a rotation together: when you know some of them, the others follow. Here is a rotation $R$ of space with five known entries:

$$
R = {{ k1.R_holes | tex }}
$$

Two orthonormal columns $r_1$ and $r_2$ leave two candidates for the third: a vector $v$ of length 1 at a right angle to both, and $-v$. A rotation takes one of them, and a mirror image takes the other. For a rotation, the third column is the cross product of the first two, in that order:

$$
r_3 = r_1 \times r_2
$$

## Task

1. Compute $M^\top M$ for your drifted matrix $M$.
2. Find the four missing entries of $R$: the {{ k1.place }} entry of the second column, and the third column.

## What to submit

- $M^\top M$: two rows of two boxes. Every entry is an exact decimal with two digits after the point at most, such as 2.05.
- $R$, all nine entries, the known ones too, entry by entry as you would write it on paper. Type a fraction as `2/{{ frame.den }}`.

Both must be exact.

## Note

Two conditions contain the missing entry of $r_2$ and no other unknown: its length, and its right angle with the first column. One of them leaves the sign open, and the other does not.
