---
title: The first column
kind: answer
fields: [l21, l31, M1]
label_l21: "The multiplier $\ell_{21}$: what row 1 of $M = {{ M | tex }}$ is multiplied by before it is subtracted from row 2"
label_l31: "The multiplier $\ell_{31}$: what row 1 of $M$ is multiplied by before it is subtracted from row 3"
label_M1: "The matrix $M_1$: $M$ after both subtractions, entry by entry as you would write it on paper"
---
## Your matches

- Match 1: the point $({{ src[0] | join(", ") }})$ lands on $({{ dst[0] | join(", ") }})$.
- Match 2: the point $({{ src[1] | join(", ") }})$ lands on $({{ dst[1] | join(", ") }})$.
- Match 3: the point $({{ src[2] | join(", ") }})$ lands on $({{ dst[2] | join(", ") }})$.

One affine map does all three:

$$
x' = a\,x + b\,y + c \qquad y' = d\,x + e\,y + f
$$

## Two systems with one matrix

Put the three matches into the formula for $x'$, one after the other:

$$
\begin{aligned} {{ left_x[0] }} &= {{ xs[0] }} \\ {{ left_x[1] }} &= {{ xs[1] }} \\ {{ left_x[2] }} &= {{ xs[2] }} \end{aligned}
$$

Then into the formula for $y'$:

$$
\begin{aligned} {{ left_y[0] }} &= {{ ys[0] }} \\ {{ left_y[1] }} &= {{ ys[1] }} \\ {{ left_y[2] }} &= {{ ys[2] }} \end{aligned}
$$

The first three equations hold only $a$, $b$ and $c$, the last three only $d$, $e$ and $f$. So the six equations are two systems of three, and the two have the same left sides. With a matrix:

$$
M \begin{bmatrix} a \\ b \\ c \end{bmatrix} = {{ xs | tex }} \qquad M \begin{bmatrix} d \\ e \\ f \end{bmatrix} = {{ ys | tex }} \qquad M = {{ M | tex }}
$$

Row $i$ of $M$ is $(x_i, y_i, 1)$: the point of match $i$ in the homogeneous coordinates of *Order of Composition*, the 1 carrying the shift. Where the points land shows only on the right-hand sides.

This checkpoint and the next work on $M$ alone. The right-hand sides come in at checkpoint 3.

<!-- page -->

## Elimination

A system of equations keeps its solutions when a multiple of one equation is subtracted from another. Elimination solves a system with this one move, used again and again to make unknowns disappear from equations. Take two equations in two unknowns:

$$
2a + b = 7 \qquad 6a + 5b = 27
$$

The first holds $a$ with the factor 2, the second with the factor 6, which is 3 times as much. Subtract 3 times the first equation from the second, and $a$ is gone from it:

$$
(6 - 3 \cdot 2)\,a + (5 - 3 \cdot 1)\,b = 27 - 3 \cdot 7 \qquad \text{which is} \qquad 2b = 6
$$

Two words go with the step. The factor 2 of $a$ in the first equation, the number the step divides by, is the **pivot**. The number $3 = 6 / 2$ is the **multiplier**: the entry to clear, divided by the pivot.

On the matrix of the system, the step is an operation on rows, $\text{row 2} - 3 \cdot \text{row 1}$:

$$
\begin{bmatrix} 2 & 1 \\ 6 & 5 \end{bmatrix} \longrightarrow \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}
$$

## Conventions

They hold in all four checkpoints.

- The rows of $M$ stay in the order of the matches. No two rows are exchanged, and no row is multiplied or divided by a number on its own.
- The only move is $\text{row } i - \ell_{ij} \cdot \text{row } j$, with row $j$ above row $i$. The result takes the place of row $i$, and row $j$ stays as it is.
- The **multiplier** $\ell_{ij}$ is the number that row $j$ is multiplied by before it is *subtracted* from row $i$. It is the entry of row $i$ in column $j$ divided by the pivot, the entry of row $j$ in column $j$, both read from the matrix as it stands when the step is made.

## Task

Make the first step on your matrix

$$
M = {{ M | tex }}
$$

With its first row, clear the first column below it. That is two subtractions: $\text{row 2} - \ell_{21} \cdot \text{row 1}$ and $\text{row 3} - \ell_{31} \cdot \text{row 1}$. Call the matrix after both of them $M_1$.

## What to submit

- The two multipliers, $\ell_{21}$ and $\ell_{31}$. A multiplier can be negative, and it can be a fraction.
- $M_1$, entry by entry as you would write it on paper: the form shows three rows of three boxes.
