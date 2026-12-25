---
title: The best single layer
kind: answer
fields: [A1, err2, kept]
label_A1: "$A_1 = \sigma_1\,u_1 v_1^\top$, the first layer of $A = {{ photo.A | tex }}$, entry by entry"
label_err2: "$\lVert A - A_1 \rVert_F^2$: the sum of the six squared differences between the pixels of $A$ and those of $A_1$"
label_kept: "$\lVert A_1 \rVert_F^2 \,/\, \lVert A \rVert_F^2$: the share of the patch that the first layer keeps, a fraction such as 2/5"
---
A patch of a real photo is not one layer: its rows are not multiples of one row. You can still keep one layer in its place, if you choose the layer that comes closest to the patch.

**The layers of any matrix.** *Turn, Stretch, Turn* wrote a matrix as $A = U \Sigma V^\top$. Multiplied out, this product is a sum of layers, one for each singular value, the largest first. A matrix with two rows has two of them:

$$
A = \sigma_1\,u_1 v_1^\top + \sigma_2\,u_2 v_2^\top, \qquad \sigma_1 \ge \sigma_2 \ge 0
$$

Here $u_i$ is column $i$ of $U$ and $v_i$ is column $i$ of $V$, both of length 1. The **first layer** is $A_1 = \sigma_1\,u_1 v_1^\top$.

**How far apart two patches are.** Subtract them pixel by pixel, square every difference, add the squares and take the root. This is the length of the difference, as in *The Transpose Leads Back*. It is written $\lVert A - B \rVert_F$, the **Frobenius norm** of $A - B$. In the same way, $\lVert A \rVert_F$ is the root of the sum of the squared pixels of one patch.

Of all the layers there are, $A_1$ is the one closest to $A$ in this norm. The page after this one shows why.

## Your patch

$$
A = {{ photo.A | tex }}
$$

![Your patch: two rows of three pixels.](figure:photo_patch)

For your patch, $\sigma_1^2$ and $\sigma_2^2$ are whole numbers.

## What to submit

- $A_1$: two rows of three entries. No square root is left in it: every entry is a whole number or a fraction.
- $\lVert A - A_1 \rVert_F^2$: the squared distance from your patch to its first layer. It is squared, so there is no root to take.
- $\lVert A_1 \rVert_F^2 \,/\, \lVert A \rVert_F^2$: the share of the patch that the first layer keeps, a number between 0 and 1.

<!-- hints -->
$A$ and $A^\top$ multiply in two orders.

<!-- hint -->
Each column of $A_1$ is a shadow. On which line?
<!-- /hints -->
