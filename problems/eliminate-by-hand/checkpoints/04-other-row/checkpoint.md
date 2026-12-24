---
title: The other row
kind: answer
fields: [L, z, def]
label_L: "The matrix $L$ with $M = LU$, ones on its diagonal and zeros above it, entry by entry as you would write it on paper"
label_z: "The solution $z$ of $Lz = y'$ for $y' = {{ ys | tex }}$: top entry in the top box"
label_def: "The second row of the map: $d$ in the top box, $e$ in the middle, $f$ in the bottom"
---
The system for the second row of the map has the $y$ coordinates of the landing points on its right:

$$
M \begin{bmatrix} d \\ e \\ f \end{bmatrix} = y' \qquad M = {{ M | tex }} \qquad y' = {{ ys | tex }}
$$

The matrix is the same, so its elimination is done already:

$$
U = {{ show.U | tex }} \qquad \ell_{21} = {{ show.l21 }} \qquad \ell_{31} = {{ show.l31 }} \qquad \ell_{32} = {{ show.l32 }}
$$

## The elimination, read backwards

Row 2 of $U$ is row 2 of $M$ minus $\ell_{21}$ times row 1, and row 1 never changed. Move the subtracted row to the other side:

$$
\text{row 2 of } M = \ell_{21} \cdot \text{row 1 of } U + \text{row 2 of } U
$$

Row 3 was changed twice, so undo both of its steps in the same way. Every row of $M$ comes out as a combination of the rows of $U$. A product of two matrices builds its rows like that too: row $i$ of $LU$ adds up the rows of $U$, with the entries of row $i$ of $L$ as the weights. So there is a matrix $L$ with

$$
M = LU
$$

It has ones on its diagonal and zeros above it: it is **lower triangular**. This is the **LU factorisation** of $M$.

## Two triangular systems

Write $w$ for the column of $d$, $e$ and $f$. The system ${Mw = y'}$ is ${L\,(Uw) = y'}$. With the name ${z = Uw}$ for the bracket, it becomes two systems, both triangular:

1. ${Lz = y'}$. Here the *first* equation holds a single unknown, so you solve from the top down: **forward substitution**.
2. ${Uw = z}$. Back substitution, as before.

![$L$ has its numbers on and below the diagonal, $U$ on and above it. The arrows show the order in which you solve.](figure:two_solves)

## What to submit

- $L$, entry by entry as you would write it on paper.
- $z$, the solution of ${Lz = y'}$, top entry in the top box.
- The second row of the map, from ${Uw = z}$: $d$ in the top box, $e$ in the middle, $f$ in the bottom.

<!-- hints -->
Row 3 of $M$: how much of each row of $U$?

<!-- hint -->
Second step on row 3: the old row 2, or the new one?
<!-- /hints -->
