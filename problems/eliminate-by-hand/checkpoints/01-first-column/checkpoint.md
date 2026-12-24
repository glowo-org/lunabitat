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

![Your three points (black) and where they must land (green): point 1 on $1'$, point 2 on $2'$, point 3 on $3'$.](figure:your_matches)

You are looking for the one affine map that does all three. Put the matches into its formula $x' = a\,x + b\,y + c$, and each match gives one equation:

$$
\begin{aligned} {{ left_x[0] }} &= {{ xs[0] }} \\ {{ left_x[1] }} &= {{ xs[1] }} \\ {{ left_x[2] }} &= {{ xs[2] }} \end{aligned}
$$

The formula $y' = d\,x + e\,y + f$ gives three more equations, for $d$, $e$ and $f$. The numbers on their left are the same, because they come from the same three points. So you have two systems with one matrix $M$:

$$
M \begin{bmatrix} a \\ b \\ c \end{bmatrix} = {{ xs | tex }} \qquad M \begin{bmatrix} d \\ e \\ f \end{bmatrix} = {{ ys | tex }} \qquad M = {{ M | tex }}
$$

Row $i$ of $M$ is $(x_i, y_i, 1)$: the point of match $i$, with a 1 for the shift. For now you work on $M$ alone; the right-hand sides come back later.

## One step of elimination

Subtract a multiple of one equation from another: the solutions stay the same, and with the right multiple an unknown disappears. An example:

$$
2a + b = 7 \qquad 12a + 7b = 45
$$

Subtract 6 times the first equation from the second, and $a$ is gone:

$$
(12 - 6 \cdot 2)\,a + (7 - 6 \cdot 1)\,b = 45 - 6 \cdot 7 \qquad \text{which is} \qquad b = 3
$$

The 2 in front of $a$ is the **pivot**. The 6 is the **multiplier**: the entry you want to clear, divided by the pivot, $12 / 2$.

![The example as a matrix: the pivot (blue) and the entry to clear (orange), before and after ${\text{row 2} - 6 \cdot \text{row 1}}$.](figure:example_step)

## Conventions

They hold for the whole problem.

- The rows of $M$ stay in the order of the matches. You never exchange two rows, and you never multiply or divide a row by a number on its own.
- The only move is ${\text{row } i - \ell_{ij} \cdot \text{row } j}$, with row $j$ above row $i$. The result replaces row $i$.
- The multiplier $\ell_{ij}$ is what row $j$ is multiplied by before it is *subtracted* from row $i$. Read the entry to clear and the pivot from the matrix as it is at the moment of the step.

## Task

Make the first step on your $M$: use row 1 to clear the first column below it. That is two subtractions, ${\text{row 2} - \ell_{21} \cdot \text{row 1}}$ and ${\text{row 3} - \ell_{31} \cdot \text{row 1}}$. Call the matrix after both of them $M_1$.

## What to submit

- The two multipliers, $\ell_{21}$ and $\ell_{31}$. A multiplier can be negative, and it can be a fraction.
- $M_1$, entry by entry as you would write it on paper.
