---
title: A frame, tested
kind: answer
fields: [G, R]
label_G: "$M^\top M$ for $M = {{ frame.M | tex }}$: two rows of two boxes, each entry exact, as a decimal such as 2.05"
label_R: "The rotation matrix $R$ whose first column is ${{ k1.r1 | tex }}$ and whose second column is ${{ k1.r2 | tex }}$, with a number to find in place of the question mark: all nine entries, entry by entry as you would write it on paper, a fraction as 2/{{ frame.den }}"
---
## Length 1, and a right angle

Look at the two arrows in the picture. They are the columns of this matrix:

$$
Q = \begin{bmatrix} 0.8 & -0.6 \\ 0.6 & 0.8 \end{bmatrix}
$$

![The columns $q_1$ and $q_2$ of $Q$, and the circle of radius 1. Both arrows end on the circle, and they stand at a right angle.](figure:unit_and_square)

Each arrow has length 1, and the two stand at a right angle. Such a pair is called **orthonormal**. Dot products say the same thing without a picture:

$$
q_1 \cdot q_1 = 1 \qquad q_2 \cdot q_2 = 1 \qquad q_1 \cdot q_2 = 0
$$

The first two are the squared lengths. The third is zero because of the right angle.

## One product holds the whole test

In *Points as Rows* you computed $D^\top D$ for a table $D$, and every entry was a column of $D$ dotted with a column of $D$. Do the same with $Q$:

$$
Q^\top Q = \begin{bmatrix} q_1 \cdot q_1 & q_1 \cdot q_2 \\ q_2 \cdot q_1 & q_2 \cdot q_2 \end{bmatrix} = \begin{bmatrix} 0.64 + 0.36 & -0.48 + 0.48 \\ -0.48 + 0.48 & 0.36 + 0.64 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
$$

So the columns of a matrix are orthonormal exactly when

$$
Q^\top Q = I
$$

The ones on the diagonal say that every column has length 1. The zeros say that any two columns stand at a right angle. A square matrix that passes this test is called an **orthogonal matrix**. Every rotation is one.

## A rotation that has drifted

A tracker follows the direction of a camera as a rotation matrix. Many times a second it multiplies that matrix by a small rotation, and each product is rounded. After many thousands of products the matrix is no longer exactly a rotation: it has **drifted**. Nothing warns you. The matrix still looks like a rotation, and it still turns points, but it also stretches them a little.

The test finds the drift. Here is a matrix $M$ of the plane that was a rotation once. Real drift is tiny, and this one is large, so that you can see it and compute it by hand:

$$
M = {{ frame.M | tex }}
$$

![The columns $m_1$ and $m_2$ of your $M$, and the circle of radius 1.](figure:your_drift)

<!-- page -->

## Nine entries, little freedom

A rotation of space has three columns and nine entries. The test ties them together. Each column has length 1: that makes three conditions. Any two columns stand at a right angle: three more. So the nine entries are far from free. When you know some of them, the others follow.

Try it in the plane first. A matrix with orthonormal columns has the first column $(\tfrac{5}{13}, \tfrac{12}{13})$, and of its second column you only know the bottom entry: $(\,?\,, \tfrac{5}{13})$. The right angle gives one equation for the missing number:

$$
\tfrac{5}{13} \cdot \,?\, + \tfrac{12}{13} \cdot \tfrac{5}{13} = 0 \qquad \text{so} \qquad ? = -\tfrac{12}{13}
$$

In space there is one thing more. Two orthonormal columns leave two candidates for the third: a vector $v$ that is at a right angle to both, with length 1, and $-v$. A rotation takes one of them and a mirror image takes the other. For a rotation, the third column is the cross product of the first two, in that order:

$$
r_3 = r_1 \times r_2
$$

Then $r_1$, $r_2$, $r_3$ lie like the $x$, $y$ and $z$ axes: a right-handed frame.

## A rotation with holes

Here is a rotation matrix $R$ of space. Five of its entries are known:

![Your $R$. The first column is complete. The second column lacks one entry, and the third column is missing.](figure:holes)

$$
r_1 = {{ k1.r1 | tex }} \qquad r_2 = {{ k1.r2 | tex }}
$$

## Task

1. Compute $M^\top M$ for your drifted matrix $M$.
2. Find the four missing entries of $R$: the {{ k1.place }} entry of the second column, and the third column.

## What to submit

- $M^\top M$: two rows of two boxes. Every entry is an exact decimal with two digits after the point at most, such as 2.05.
- $R$, all nine entries, the known ones too: three rows of three boxes, entry by entry as you would write it on paper. Type a fraction as `2/{{ frame.den }}`.

Both must be exact.

## Note

Two of the six conditions hold the missing entry of $r_2$ and nothing else that is unknown. One of them leaves its sign open, and the other does not.
