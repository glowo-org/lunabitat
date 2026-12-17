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

## The null space

The **null space** of a matrix $A$ is the set of all vectors $x$ with $Ax = 0$: everything that $A$ sends to zero.

The zero vector is always in it. And if $x$ and $x'$ are in it, so are their sum and every multiple of them, because $A(x + x') = Ax + Ax'$ and $A(t\,x) = t\,Ax$. So a null space is never "a few vectors". It is the zero vector alone, or a whole line through the origin, or a whole plane through the origin, or something larger in more dimensions.

![The shapes a null space can have, in a space of three unknowns. A line through the origin is every multiple of one vector; a plane through the origin is every combination of two.](figure:null_shapes)

You describe such a set by a **basis**: a few of its vectors, none of them a combination of the others, whose combinations give the whole set. The number of vectors in a basis is the **dimension** of the null space. A line through the origin has a basis of one vector, and a plane a basis of two.

Row operations do not change the solutions of $Ax = 0$. So a matrix and its reduced row echelon form have the same null space, and the reduced form lets you read it off.

## Reading it off

Take the $R$ of the example in checkpoint 1, and call the four unknowns $x_1$ to $x_4$:

$$
\begin{bmatrix} 1 & 2 & 0 & 3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}
$$

**Pivot variables and free variables.** Columns 1 and 3 have a pivot, so $x_1$ and $x_3$ are the pivot variables. The other columns belong to the free variables, $x_2$ and $x_4$.

**One equation for each pivot variable.** A row with a pivot holds exactly one pivot variable. Solve that row for it:

$$
x_1 = -2\,x_2 - 3\,x_4 \qquad x_3 = -x_4
$$

The free variables may take any values, and the pivot variables follow from them.

**One special solution for each free variable.** Set that free variable to 1 and the other free variables to 0:

$$
(x_2, x_4) = (1, 0) \ \text{gives} \ \begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix} \qquad (x_2, x_4) = (0, 1) \ \text{gives} \ \begin{bmatrix} -3 \\ 0 \\ -1 \\ 1 \end{bmatrix}
$$

Every solution is $x_2$ times the first plus $x_4$ times the second, and neither is a multiple of the other. So the special solutions are a basis of the null space, which here has dimension 2.

A matrix with a pivot in every column has no free variable, and its null space is the zero vector alone. None of the three matrices below is like that.

<!-- page -->

## Three null spaces

**The three lines.** A vector $p$ with $Ap = 0$ is on all three lane markings. The null space of $A$ holds every such vector.

![Your three lines again, as in checkpoint 1.](figure:your_lines)

**One line.** Take $l_1$ alone, as a matrix with a single row:

$$
\begin{bmatrix} {{ A[0] | join(' & ') }} \end{bmatrix}
$$

Its null space holds every vector $p$ with $l_1 \cdot p = 0$.

**Three points of space.** A calibrated depth camera gives, for each pixel it has measured, the point of space that the pixel sees: three coordinates $(X, Y, Z)$. In the image, a line is $a x + b y + c = 0$. In space, a plane is written the same way, with one more term:

$$
a X + b Y + c Z + d = 0
$$

Write the plane as the vector $\pi = (a, b, c, d)$ and the point as $(X, Y, Z, 1)$. The point lies on the plane exactly when the dot product of the two is 0, and any multiple of $\pi$ that is not zero is the same plane. Your camera gives three such points:

$$
P_1 = ({{ pts[0] | join(', ') }}) \qquad P_2 = ({{ pts[1] | join(', ') }}) \qquad P_3 = ({{ pts[2] | join(', ') }})
$$

Stack them, each with its 1, as the rows of a matrix:

$$
M = {{ M | tex }}
$$

Then $M \pi = 0$ says that the plane $\pi$ passes through all three points, and the null space of $M$ holds every such $\pi$. Nobody has reduced this matrix yet: that is part of your work.

## Task

Find a basis of each of the three null spaces.

## What to submit

Three bases. In each box, every vector gets a row of its own, with its entries separated by spaces. How many vectors a basis has is part of the answer.

Any basis of the right null space passes. So you may multiply a vector by a number to clear its fractions, and the vectors do not have to be the special solutions.
