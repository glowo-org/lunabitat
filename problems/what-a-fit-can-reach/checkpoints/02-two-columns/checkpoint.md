---
title: Onto two columns
kind: answer
fields: [P, p, e]
label_P: "The matrix $P$ that projects onto the plane of the columns of $A = {{ two.A | tex }}$: three rows of three boxes"
label_p: "The fitted patch $p = P\,b$ for $b = {{ two.b | tex }}$: the left pixel in the top box"
label_e: "The leftover $e = b - p$: the left pixel in the top box"
---
## Two patterns at once

Now there are two patterns, $a_1$ and $a_2$. Think of an overall brightness and the glow of a lamp, or of two templates that a patch may be a mix of. Put them side by side as the columns of a matrix $A$. It has one row for each pixel and one column for each pattern, as in *The Line Nobody Is On*: one row for each measurement, one column for each unknown.

A patch that is made of the two patterns and nothing else is

$$
w_1\,a_1 + w_2\,a_2 = A\,w
$$

Take every pair of amounts $w_1$, $w_2$. The patches that you get fill a plane through the origin, the plane of the two columns. Books call it the **column space** of $A$. Whatever $w$ is, the fit $A\,w$ lies in this plane. It can reach nothing else.

![Your two patterns $a_1$ (blue) and $a_2$ (orange) as arrows in space, and a piece of the plane of all their mixes (gray). Your patch $b$ (black) is not in that plane. The axes 1, 2 and 3 are the three pixels, and a dashed line drops from each tip to the floor.](figure:two_given)

Your patch $b$ is not in the plane, so no mix of the patterns equals it. Least squares takes the mix nearest to $b$. Call it $p$, the **fitted patch**. The leftover is $e = b - p$.

<!-- page -->

## From the normal equations to a matrix

You know how to find the best $w$. The leftover has to be orthogonal to both columns, and that gave the normal equations:

$$
A^\top A\,w = A^\top b
$$

Your two columns do not lie on one line, so $A^\top A$ has an inverse, and $w = (A^\top A)^{-1} A^\top b$. The fitted patch is $A$ times this $w$:

$$
p = A\,w = A\,(A^\top A)^{-1} A^\top\,b
$$

Again, everything in front of $b$ is made of the patterns alone:

$$
P = A\,(A^\top A)^{-1} A^\top
$$

This is the projection matrix onto the plane of the columns. With a single column $a$ it is the matrix of the last checkpoint: $A^\top A$ is then the number $a^\top a$, and its inverse is the division. With two columns, the division becomes the inverse of a $2 \times 2$ matrix, which you know from *Undoing a Warp*.

Do not split $(A^\top A)^{-1}$ into $A^{-1}$ and $(A^\top)^{-1}$. $A$ is not square, and it has no inverse.

## An example: a brightness and a ramp

Take the constant pattern $a_1 = (1, 1, 1)$ and a ramp $a_2 = (0, 1, 2)$, which grows evenly from left to right. A mix of the two is a patch whose three pixels rise or fall in even steps.

$$
A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix} \qquad A^\top A = \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix} \qquad (A^\top A)^{-1} = \frac{1}{6}\begin{bmatrix} 5 & -3 \\ -3 & 3 \end{bmatrix}
$$

Keep the $\tfrac{1}{6}$ outside, and multiply the whole-number matrices: first $A$ times the middle one, then the result times $A^\top$.

$$
A\begin{bmatrix} 5 & -3 \\ -3 & 3 \end{bmatrix} = \begin{bmatrix} 5 & -3 \\ 2 & 0 \\ -1 & 3 \end{bmatrix} \qquad P = \frac{1}{6}\begin{bmatrix} 5 & -3 \\ 2 & 0 \\ -1 & 3 \end{bmatrix}\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \end{bmatrix} = \frac{1}{6}\begin{bmatrix} 5 & 2 & -1 \\ 2 & 2 & 2 \\ -1 & 2 & 5 \end{bmatrix}
$$

For the patch $b = (1, 5, 3)$ this gives $p = P\,b = (2, 3, 4)$ and $e = b - p = (-1, 2, -1)$.

![The patch $(1, 5, 3)$ (black), the nearest mix of a constant brightness and a ramp (green), and what is left (purple). The green bars rise in even steps: their tops lie on one straight line.](figure:ramp_example)

The division comes last, and that keeps the work in whole numbers. Do the same with your matrices: the inverse of a $2 \times 2$ matrix is 1 over its determinant times a whole-number matrix, and the 1 over the determinant can wait until the end.

## Task

Your two patterns are the columns of $A$, and $b$ is your patch:

$$
A = {{ two.A | tex }} \qquad b = {{ two.b | tex }}
$$

1. Build the matrix $P$ that projects onto the plane of the columns of $A$.
2. Find the fitted patch $p = P\,b$.
3. Find the leftover $e = b - p$.

## What to submit

- $P$: three rows of three boxes. Its entries are fractions. You may reduce them or not: the form reads `12/16` and `3/4` as the same number.
- $p$: the left pixel in the top box.
- $e$: the left pixel in the top box. It is $b$ minus $p$.

The checkpoint passes when all three are right. Two checks before you send: $P$ is symmetric, and $P\,A$ must give $A$ back, since each pattern is already in the plane.
