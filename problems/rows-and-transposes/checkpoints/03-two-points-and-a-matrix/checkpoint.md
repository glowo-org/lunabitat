---
title: Two points and a matrix
kind: answer
fields: [s, l]
label_s: "The number $x'^\top F x$ for $F = {{ F | tex }}$, $x = ({{ x1 | join(', ') }})$ and $x' = ({{ x2 | join(', ') }})$"
label_l: "The vector $l$ with $x'^\top F y = l \cdot y$ for every $y$, where $x' = ({{ x2 | join(', ') }})$ stays as it is: its three entries from top to bottom"
---
## A dot product is a product of matrices

Take two columns $a$ and $b$ with the same number of entries, and transpose the first. $a^\top$ is a row, and a row times a column is the smallest product of matrices there is: one row meets one column.

$$
a^\top b = a_1 b_1 + a_2 b_2 + \dots + a_n b_n = a \cdot b
$$

So $a \cdot b$ and $a^\top b$ are two ways to write the same number.

## A number from two points and a matrix

Now put a matrix between the row and the column. For a matrix $F$ with three rows and three columns, and two vectors $x$ and $x'$ with three entries each,

$$
x'^\top F x
$$

is a number too. $Fx$ is a column, and the row $x'^\top$ times that column is the dot product $x' \cdot (Fx)$.

Vision uses such numbers on pairs of photos. A point $(u, v)$ of an image is given a third entry, a 1, and becomes the vector $(u, v, 1)$: these are the homogeneous coordinates of *Normals, Areas and Lines Through Points*. Then $x$ is a point of the first photo, $x'$ a point of the second, and $F$ is a matrix that belongs to the two photos together. What the number says about the two points can wait for the next page. Here you only compute with it.

## Your points

$$
F = {{ F | tex }} \qquad x = {{ x1 | tex }} \qquad x' = {{ x2 | tex }}
$$

## Task

1. Compute the number $s = x'^\top F x$.
2. Now keep $x'$ as it is and put any vector $y$ with three entries in the place of $x$. There is exactly one vector $l$ for which

$$
x'^\top F y = l \cdot y \qquad \text{for every vector } y \text{ with three entries}
$$

Find $l$.

## What to submit

- $s$: one number.
- $l$: its three entries from top to bottom. The equation fixes this vector completely, its length and sign included, so a multiple of it does not pass.
