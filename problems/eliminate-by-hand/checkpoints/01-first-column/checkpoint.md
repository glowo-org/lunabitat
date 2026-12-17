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

![Your three points (black) and where they must land (green). Follow the dashed arrows: point 1 lands on $1'$, point 2 on $2'$, point 3 on $3'$.](figure:your_matches)

You are looking for one affine map that does all three:

$$
x' = a\,x + b\,y + c \qquad y' = d\,x + e\,y + f
$$

## Two systems with one matrix

Put the three matches into the formula for $x'$, one after the other. Each match gives one equation:

$$
\begin{aligned} {{ left_x[0] }} &= {{ xs[0] }} \\ {{ left_x[1] }} &= {{ xs[1] }} \\ {{ left_x[2] }} &= {{ xs[2] }} \end{aligned}
$$

Do the same with the formula for $y'$:

$$
\begin{aligned} {{ left_y[0] }} &= {{ ys[0] }} \\ {{ left_y[1] }} &= {{ ys[1] }} \\ {{ left_y[2] }} &= {{ ys[2] }} \end{aligned}
$$

Look at the unknowns. The first three equations hold only $a$, $b$ and $c$; the last three hold only $d$, $e$ and $f$. So you have two separate systems of three equations. Now look at the numbers on the left: they are the same in both systems, because they are the coordinates of your three points. Only the right-hand sides differ. With one matrix $M$:

$$
M \begin{bmatrix} a \\ b \\ c \end{bmatrix} = {{ xs | tex }} \qquad M \begin{bmatrix} d \\ e \\ f \end{bmatrix} = {{ ys | tex }} \qquad M = {{ M | tex }}
$$

Row $i$ of $M$ is $(x_i, y_i, 1)$: the point of match $i$, with a 1 that carries the shift. These are the homogeneous coordinates of *Order of Composition*. Where the points land shows only on the right-hand sides.

So the work on $M$ serves both systems. For now you work on $M$ alone; the right-hand sides come back later.

<!-- page -->

## Elimination

Elimination uses one move, again and again: subtract a multiple of one equation from another. The solutions stay the same, and if you choose the multiple well, an unknown disappears. Look at two equations in two unknowns:

$$
2a + b = 7 \qquad 12a + 7b = 45
$$

The second equation has $12a$, which is 6 times the $2a$ of the first. Subtract 6 times the first equation from the second, and $a$ is gone:

$$
(12 - 6 \cdot 2)\,a + (7 - 6 \cdot 1)\,b = 45 - 6 \cdot 7 \qquad \text{which is} \qquad b = 3
$$

Two words go with this step. The 2 in front of $a$ in the first equation is the **pivot**: the number you divide by. The 6 is the **multiplier**: the entry you want to clear, divided by the pivot, $6 = 12 / 2$.

On the matrix of the system, the step works on rows: $\text{row 2} - 6 \cdot \text{row 1}$.

![The example as a matrix. Left: the pivot (blue) and the entry to clear (orange). Right: after $\text{row 2} - 6 \cdot \text{row 1}$ that entry is 0. The rest of row 2 changed too: $7 - 6 \cdot 1 = 1$.](figure:example_step)

## Conventions

They hold for the whole problem.

- The rows of $M$ stay in the order of the matches. You never exchange two rows, and you never multiply or divide a row by a number on its own.
- The only move is $\text{row } i - \ell_{ij} \cdot \text{row } j$, with row $j$ above row $i$. The result replaces row $i$; row $j$ stays as it is.
- The **multiplier** $\ell_{ij}$ is the number that row $j$ is multiplied by before it is *subtracted* from row $i$. It is the entry of row $i$ in column $j$ divided by the pivot, the entry of row $j$ in column $j$. Read both from the matrix as it is at the moment of the step.

## Task

Make the first step on your matrix $M$: use row 1 to clear the first column below it.

![Your $M$: the pivot of the first step (blue) and the two entries it clears (orange).](figure:your_first_step)

That is two subtractions: $\text{row 2} - \ell_{21} \cdot \text{row 1}$ and $\text{row 3} - \ell_{31} \cdot \text{row 1}$. Call the matrix after both of them $M_1$.

## What to submit

- The two multipliers, $\ell_{21}$ and $\ell_{31}$. A multiplier can be negative, and it can be a fraction.
- $M_1$, entry by entry as you would write it on paper: the form shows three rows of three boxes.
