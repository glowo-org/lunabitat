---
title: Two points and a matrix
kind: answer
fields: [s, l]
label_s: "The number $x'^\top F x$ for $F = {{ F | tex }}$, $x = ({{ x1 | join(', ') }})$ and $x' = ({{ x2 | join(', ') }})$"
label_l: "The vector $l$ with $x'^\top F y = l \cdot y$ for every $y$, where $x' = ({{ x2 | join(', ') }})$ stays as it is: its three entries from top to bottom"
---
A dot product is a product of matrices too. Transpose the column $a$, and the row $a^\top$ meets the column $b$: one row, one column, one number.

$$
a^\top b = a_1 b_1 + a_2 b_2 + \dots + a_n b_n = a \cdot b
$$

Two photos of one scene lead to such a product. A point $x$ of the first photo does not tell you where the same point of the scene is in the second photo, but it gives a **line** on which it must be. That line is $F x$, where $F$ is the **fundamental matrix** of the two photos.

![Your $x$ in the first photo, and the line $F x$ in the second, next to your $x'$. Your $x'$ is {% if near_brief %}very close to that line, but not on it{% else %}not on that line{% endif %}.](figure:two_photos)

Points and lines are written in [homogeneous coordinates](concept:homogeneous-coordinates): the point $(u, v)$ is the vector $(u, v, 1)$, and a vector $(a, b, c)$ stands for the line $a u + b v + c = 0$. So $x'$ lies on the line $F x$ exactly when $x' \cdot (F x) = 0$. Written as a product, this number is

$$
x' \cdot (F x) = x'^\top F x
$$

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
- $l$: its three entries from top to bottom. The equation fixes its length and sign too, so a multiple of it does not pass.

<!-- hints -->
For $l$: in $x'^\top F y$ you may choose which product to do first. Which choice leaves $y$ on its own? And what shape is everything that stands before it?

<!-- hint -->
$(x'^\top F)\,y$ is a row times $y$, and you have just read that $a^\top b = a \cdot b$. So what must $l$ hold, so that $l \cdot y$ equals that row times $y$, for every $y$?
<!-- /hints -->
