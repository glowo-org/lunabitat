---
title: The second column
kind: answer
fields: [l32, U]
label_l32: "The multiplier $\ell_{32}$: what row 2 of $M_1 = {{ show.M1 | tex }}$ is multiplied by before it is subtracted from row 3"
label_U: "The upper-triangular matrix $U$ that the elimination ends with, entry by entry as you would write it on paper"
---
The second step is the same move on rows 2 and 3, ${\text{row 3} - \ell_{32} \cdot \text{row 2}}$. It clears the last entry below the diagonal.

![Your $M_1$. Row 1 and column 1 are finished (gray). The pivot of the second step is blue, and the entry it clears is orange.](figure:your_second_step)

Read the pivot and the entry to clear from $M_1$. After the step, every entry below the diagonal is zero. A matrix like this is called **upper triangular**, and the one that elimination ends with is named $U$. The first entry of each of its rows that is not zero is the **pivot** of that row, so $U$ has three pivots, on its diagonal.

Elimination without row exchanges needs every pivot to be different from zero. Your matches are listed in an order where that is so.

## What to submit

Finish the elimination of $M$, under the conventions of checkpoint 1.

- $\ell_{32}$, the multiplier of the second step.
- $U$, entry by entry as you would write it on paper.
