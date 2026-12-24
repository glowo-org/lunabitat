---
title: Sent to zero
kind: answer
fields: [point, line, planes]
label_point: "A basis of the null space of $A = {{ A | tex }}$, the three lines of checkpoint 1: each vector on a row of its own, three entries"
label_line: "A basis of the null space of $\begin{bmatrix} {{ A[0] | join(' & ') }} \end{bmatrix}$, the matrix whose only row is $l_1$: each vector on a row of its own, three entries"
label_planes: "A basis of the null space of $M = {{ M | tex }}$, the three points of space: each vector on a row of its own, four entries"
up_to_point: span
up_to_line: span
up_to_planes: span
---
From checkpoint 1 you have

$$
A = {{ A | tex }} \qquad R = {{ show.R | tex }}
$$

The **null space** of a matrix $A$ is the set of all vectors $x$ with $Ax = 0$: everything that $A$ sends to zero. It is the freedom that the equations leave.

Every combination of vectors of the null space is in it too. So it is the zero vector alone, or a whole line through the origin, or a whole plane through the origin, or something larger in more dimensions.

![The shapes a null space can have, in a space of three unknowns. A line through the origin is every multiple of one vector; a plane through the origin is every combination of two.](figure:null_shapes)

You describe it by a **basis**: a few of its vectors, none of them a combination of the others, whose combinations give the whole set. The number of vectors in a basis is the **dimension** of the null space.

A matrix and its reduced row echelon form have the same null space, and the reduced form is easier to read. An unknown whose column has no pivot is a **free variable**: it may take any value, and the rows then give you the unknowns with a pivot. So each choice of values for the free variables gives one vector of the null space.

## Three null spaces

**The three lines.** The null space of $A$ holds every vector $p$ with $l_1 \cdot p = 0$, $l_2 \cdot p = 0$ and $l_3 \cdot p = 0$.

**One line.** Take $l_1$ alone, as a matrix with a single row:

$$
\begin{bmatrix} {{ A[0] | join(' & ') }} \end{bmatrix}
$$

Its null space holds every vector $p$ with $l_1 \cdot p = 0$.

**Three points of space.** A depth camera has measured three points $(X, Y, Z)$:

$$
P_1 = ({{ pts[0] | join(', ') }}) \qquad P_2 = ({{ pts[1] | join(', ') }}) \qquad P_3 = ({{ pts[2] | join(', ') }})
$$

A plane in space is written like a line in the image, with one more term: ${a X + b Y + c Z + d = 0}$. Write the plane as $\pi = (a, b, c, d)$ and a point as $(X, Y, Z, 1)$. The point lies on the plane exactly when their dot product is 0. Stack the three points as rows:

$$
M = {{ M | tex }}
$$

The null space of $M$ holds every plane $\pi$ that passes through all three points. This matrix is not reduced yet.

## What to submit

A basis of each of the three null spaces. In each box, every vector gets a row of its own, with its entries separated by spaces. How many vectors a basis has is part of the answer.

Any basis of the right null space passes. So you may multiply a vector by a number to clear its fractions.

<!-- hints -->
The rows of $R$ as equations, in three unknowns?

<!-- hint -->
Two free variables: are the multiples of one vector enough?
<!-- /hints -->
