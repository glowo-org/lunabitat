---
title: Onto one direction
kind: answer
fields: [P, left]
label_P: "The matrix $P$ that projects onto the line of $a = {{ one.a | tex }}$: three rows of three boxes, entry by entry as you would write it on paper"
label_left: "What $P$ leaves of the patch $b = {{ one.b | tex }}$: the leftover $b - P\,b$, the left pixel in the top box"
---
## Something in the patch that should not count

A patch often holds something that says nothing about the scene. The exposure adds the same brightness to every pixel. A lamp at the side adds a glow that is strong in one pixel and weak in the next. Before two patches are compared, that part should go.

Suppose you know its **pattern**: how strongly it shows in each pixel. A patch is three pixels here, so a pattern is a vector with three entries too. Call it $a$. A patch may hold any amount of the pattern: $g\,a$, for some number $g$. You know $a$. You do not know $g$.

![Your pattern $a$ (blue) and your patch $b$ (black). Each bar is one pixel, the left pixel first. A bar that points down is darker than the middle gray.](figure:one_given)

How much of the pattern is in the patch? You have met this question. It is the fit with one unknown of *The Line Nobody Is On*, $g\,a \approx b$, and the best amount is

$$
g = \frac{a \cdot b}{a \cdot a}
$$

The patch then splits into two parts. The part $g\,a$ is all that the pattern can explain. The leftover $b - g\,a$ is orthogonal to $a$: nothing of the pattern is in it any more. The leftover is the patch that you compare.

<!-- page -->

## One matrix for every patch

A matcher does this for thousands of patches, always with the same pattern. So look at the part along $a$ once more, and move its pieces around:

$$
g\,a = a\,\frac{a \cdot b}{a \cdot a} = \frac{a\,(a^\top b)}{a^\top a} = \frac{a\,a^\top}{a^\top a}\;b
$$

The dot product $a \cdot b$ is the row $a^\top$ times the column $b$, as in *Points as Rows*. The last step only moves the brackets: $a\,(a^\top b) = (a\,a^\top)\,b$.

Now read the result. Everything in front of $b$ is made of $a$ alone:

$$
P = \frac{a\,a^\top}{a^\top a}
$$

Mind the order of the two products. $a^\top a$ is a row times a column: one number. $a\,a^\top$ is a column times a row: a matrix with three rows and three columns. Its entry in row $i$ and column $j$ is $a_i\,a_j$.

$P$ is the **projection matrix** onto the line of $a$. Multiply any patch by it, and you get the part of that patch along $a$. The matcher builds $P$ once, before it has seen a single patch.

## An example: the constant pattern

Take the simplest pattern, the same brightness in all three pixels: $a = (1, 1, 1)$. Then $a^\top a = 3$, and every product $a_i\,a_j$ is 1:

$$
P = \frac{1}{3}\begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}
$$

Multiply a patch by this matrix. Every entry of $P\,b$ is $\tfrac{1}{3}(b_1 + b_2 + b_3)$, the mean of the patch. For $b = (5, 2, 2)$ the mean is 3, so $P\,b = (3, 3, 3)$, and the leftover is $b - P\,b = (2, -1, -1)$.

![The patch $(5, 2, 2)$, split by the constant pattern: its mean in every pixel (green) and what is left (purple). The purple bars add up to zero.](figure:mean_example)

So "subtract the mean" is a projection. The matrix that does the whole step is $I - P$, because $(I - P)\,b = b - P\,b$.

Your pattern is not constant, so your $P$ is not this matrix.

## Task

Your pattern and your patch are

$$
a = {{ one.a | tex }} \qquad b = {{ one.b | tex }}
$$

1. Build the matrix $P$ that projects onto the line of $a$.
2. Find the leftover $b - P\,b$: your patch with the pattern removed.

## What to submit

- $P$: three rows of three boxes, entry by entry as you would write it on paper. Type a fraction as a fraction, such as `3/16`. Do not round.
- The leftover $b - P\,b$: the left pixel in the top box. Mind the order of the subtraction: $b$ minus $P\,b$.

The checkpoint passes when both are right. Two checks before you send: $P$ is symmetric, and $P\,a$ must give $a$ back.
