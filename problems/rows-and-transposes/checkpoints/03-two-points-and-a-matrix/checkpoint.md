---
title: Two points and a matrix
kind: answer
fields: [s, l]
label_s: "The number $x'^\top F x$ for $F = {{ F | tex }}$, $x = ({{ x1 | join(', ') }})$ and $x' = ({{ x2 | join(', ') }})$"
label_l: "The vector $l$ with $x'^\top F y = l \cdot y$ for every $y$, where $x' = ({{ x2 | join(', ') }})$ stays as it is: its three entries from top to bottom"
---
## Two photos, one matrix

Take two photos of one scene from two places. A point $x$ of the first photo is the picture of some point of the scene. Where is that point in the second photo? From $x$ alone you cannot say exactly. But you can say on which **line** it must be.

For each pair of photos there is a matrix $F$ with three rows and three columns, the **fundamental matrix**, that gives you this line: it is $F x$.

![Your $x$ in the first photo, and the line $F x$ that it gives in the second photo, next to your $x'$. Your $x'$ is {% if near_brief %}very close to that line, but not on it{% else %}not on that line{% endif %}, so your two points are not pictures of the same point.](figure:two_photos)

To compute with points and lines, write them in homogeneous coordinates, as in *Normals, Areas and Lines Through Points*. A point $(u, v)$ gets a third entry, a 1, and becomes the vector $(u, v, 1)$. A vector $l = (a, b, c)$ stands for the line $a u + b v + c = 0$. Then a point $x$ lies on a line $l$ exactly when $l \cdot x = 0$.

So a point $x'$ of the second photo lies on the line $F x$ exactly when

$$
x' \cdot (F x) = 0
$$

## A dot product is a product of matrices

Take two columns $a$ and $b$ with the same number of entries, and transpose the first. Now $a^\top$ is a row. A row times a column is the smallest product of matrices there is: one row meets one column, and you get one number.

![One row meets one column: the product $a^\top b$ has one entry, the dot product.](figure:row_times_column)

$$
a^\top b = a_1 b_1 + a_2 b_2 + \dots + a_n b_n = a \cdot b
$$

So $a \cdot b$ and $a^\top b$ are two ways to write the same number. The number of the two photos is therefore

$$
x' \cdot (F x) = x'^\top F x
$$

a row, a matrix and a column, which together make one number.

## Your points

$$
F = {{ F | tex }} \qquad x = {{ x1 | tex }} \qquad x' = {{ x2 | tex }}
$$

## Task

1. Compute the number $s = x'^\top F x$.
2. Now keep $x'$ as it is, and put any vector $y$ with three entries in the place of $x$. There is exactly one vector $l$ for which

$$
x'^\top F y = l \cdot y \qquad \text{for every vector } y \text{ with three entries}
$$

Find $l$.

## What to submit

- $s$: one number.
- $l$: its three entries from top to bottom. The equation fixes this vector completely, its length and sign included, so a multiple of it does not pass.
