---
title: The second column
kind: answer
fields: [l32, U]
label_l32: "The multiplier $\ell_{32}$: what row 2 of $M_1 = {{ show.M1 | tex }}$ is multiplied by before it is subtracted from row 3"
label_U: "The upper-triangular matrix $U$ that the elimination ends with, entry by entry as you would write it on paper"
---
After the first step your matrix is

$$
M_1 = {{ show.M1 | tex }}
$$

Row 1 is finished, and so is column 1. The second step works on rows 2 and 3 only.

## The second step

![Your $M_1$. Row 1 and column 1 are finished (gray). The pivot of the second step is blue, and the entry it clears is orange.](figure:your_second_step)

Look at the figure. The second step clears the orange entry: row 3, column 2. Its pivot is the blue entry just above it: row 2, column 2. The multiplier $\ell_{32}$ is the entry to clear divided by that pivot, both read from $M_1$. Subtract $\ell_{32}$ times row 2 from row 3.

After this step, every entry below the diagonal is zero. The numbers sit on the diagonal and above it, in a triangle, so a matrix like this is called **upper triangular**. The one that elimination ends with is named $U$.

## Pivots

Each row of $U$ has a **pivot**: its first entry that is not zero. In $U$ the three pivots stand on the diagonal. You divided by the first two to get the multipliers. You will divide by the third when you solve for the map.

Elimination as you do it here needs every pivot to be different from zero. When a zero turns up where a pivot should stand, rows have to be exchanged. A later problem of this block is about that. Your matches are listed in an order where it does not happen.

## Task

Finish the elimination of $M$ under the conventions of checkpoint 1: no row is exchanged, no row is rescaled, and $\ell_{ij}$ is what row $j$ is multiplied by before it is subtracted from row $i$.

## What to submit

- $\ell_{32}$, the multiplier of the second step.
- $U$, entry by entry as you would write it on paper: three rows of three boxes.
