---
title: The other row
kind: answer
fields: [L, z, def]
label_L: "The matrix $L$ with $M = LU$, ones on its diagonal and zeros above it, entry by entry as you would write it on paper"
label_z: "The solution $z$ of $Lz = y'$ for $y' = {{ ys | tex }}$: top entry in the top box"
label_def: "The second row of the map: $d$ in the top box, $e$ in the middle, $f$ in the bottom"
---
The system for the second row of the map is

$$
M \begin{bmatrix} d \\ e \\ f \end{bmatrix} = y' \qquad M = {{ M | tex }} \qquad y' = {{ ys | tex }}
$$

Here $y'$ lists the $y$ coordinates of the three landing points. From the elimination of $M$ you have

$$
U = {{ show.U | tex }} \qquad \ell_{21} = {{ show.l21 }} \qquad \ell_{31} = {{ show.l31 }} \qquad \ell_{32} = {{ show.l32 }}
$$

You could take $y'$ through the three steps, as you did with $x'$. But first look at what the multipliers record. It changes how you see elimination.

## The elimination, read backwards

Follow each row of $M$ through the elimination:

- Row 1 never changed, so it is row 1 of $U$.
- Row 2 of $U$ is row 2 of $M$ minus $\ell_{21}$ times row 1.
- Row 3 of $U$ is row 3 of $M$ minus $\ell_{31}$ times row 1, and minus $\ell_{32}$ times the new row 2, which is row 2 of $U$.

Now move the subtracted rows to the other side:

$$
\begin{aligned} \text{row 1 of } M &= \text{row 1 of } U \\ \text{row 2 of } M &= \ell_{21} \cdot \text{row 1 of } U + \text{row 2 of } U \\ \text{row 3 of } M &= \ell_{31} \cdot \text{row 1 of } U + \ell_{32} \cdot \text{row 2 of } U + \text{row 3 of } U \end{aligned}
$$

Each row of $M$ is a combination of the rows of $U$, and a product of two matrices builds its rows in exactly this way. By the rule of *Points as Rows*, the entry of a product $LU$ in row $i$ and column $j$ is row $i$ of $L$ times column $j$ of $U$. Across a whole row, that adds up the rows of $U$, with the entries of row $i$ of $L$ as the coefficients.

So the three lines are one product, $M = LU$, and they give you the matrix $L$ row by row. It has ones on its diagonal and zeros above it: $L$ is **lower triangular**. This is the **LU factorisation** of $M$: elimination writes $M$ as a product of two triangular matrices.

<!-- page -->

## Two triangular systems

Write $w$ for the column of $d$, $e$ and $f$. The system $Mw = y'$ is $L\,(Uw) = y'$. Give the bracket a name, $z = Uw$, and the one system becomes two, both triangular:

1. $Lz = y'$. Here it is the *first* equation that holds a single unknown, so you solve from the top down: **forward substitution**.
2. $Uw = z$. Back substitution, as before.

![The shapes of the two systems: $L$ has its numbers on and below the diagonal, $U$ on and above it. Forward substitution starts at the top row, back substitution at the bottom row.](figure:two_solves)

Neither needs a new elimination.

## Task

Write down $L$. Solve $Lz = y'$ for $z$, then $Uw = z$ for $w$.

## What to submit

- $L$, entry by entry as you would write it on paper: three rows of three boxes.
- $z$, the solution of $Lz = y'$, top entry in the top box.
- The second row of the map: $d$ in the top box, $e$ in the middle, $f$ in the bottom.
