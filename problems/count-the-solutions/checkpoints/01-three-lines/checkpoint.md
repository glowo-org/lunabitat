---
title: Three lines
kind: answer
fields: [R]
label_R: "The reduced row echelon form $R$ of $A = {{ A | tex }}$, entry by entry as you would write it on paper: three rows of three boxes"
---
A line detector has run on one frame of a road camera, and it reports three lane markings:

$$
\begin{aligned} l_1 &: \quad {{ eqs[0] }} \\ l_2 &: \quad {{ eqs[1] }} \\ l_3 &: \quad {{ eqs[2] }} \end{aligned}
$$

![Your three lines in the image, $y$ down. The picture has no numbers on purpose: where the lines meet is what you will compute.](figure:your_lines)

Write a pixel $(x, y)$ as the vector $p = (x, y, 1)$ and the line $a x + b y + c = 0$ as the vector $l = (a, b, c)$. The pixel is on the line exactly when $l \cdot p = 0$. Now stack the three lines as the rows of a matrix:

$$
A = {{ A | tex }}
$$

Then the equation $A p = 0$ says that $p$ is on all three lines. "Three equations, three unknowns" sounds like exactly one answer. But what matters is how many of the equations say something new, and elimination counts them.

## The reduced row echelon form

*Three Matches, One Affine Map* stopped elimination at an upper-triangular matrix. Here you go on to the end. You may use three **row operations**, in any order and as often as you like:

- exchange two rows;
- multiply a row by a number that is not zero;
- subtract a multiple of one row from another row.

None of them changes the solutions of $A p = 0$. The end is the **reduced row echelon form** $R$, where

1. the rows of zeros, if there are any, are at the bottom;
2. in every other row, the first entry that is not zero is a 1: the **pivot** of the row;
3. each pivot stands further to the right than the pivot of the row above it;
4. a pivot is the only entry of its column that is not zero.

Whichever order you work in, you end at the same $R$. Here is a matrix of another shape, with its $R$:

$$
\begin{bmatrix} 0 & 0 & 1 & 1 \\ 2 & 4 & 2 & 8 \\ 4 & 8 & 0 & 12 \end{bmatrix} \quad \longrightarrow \quad \begin{bmatrix} 1 & 2 & 0 & 3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}
$$

A column can end without a pivot, like columns 2 and 4 here. Then the next pivot comes from a column further to the right.

## What to submit

The reduced row echelon form $R$ of your $A$, entry by entry as you would write it on paper: the form shows three rows of three boxes, and every box is filled, zeros too.
