---
title: Onto one direction
kind: answer
fields: [P, left]
label_P: "The matrix $P$ that projects onto the line of $a = {{ one.a | tex }}$: three rows of three boxes, entry by entry as you would write it on paper"
label_left: "What $P$ leaves of the patch $b = {{ one.b | tex }}$: the leftover $b - P\,b$, the left pixel in the top box"
---
A lamp at the side adds a glow to a photo, strong in one pixel and weak in the next. Before two patches are compared, the glow should go. You know its **pattern** $a$: how strongly it shows in each pixel. You do not know how much of it a patch $b$ holds.

$$
a = {{ one.a | tex }} \qquad b = {{ one.b | tex }}
$$

![Your pattern and your patch. Each bar is one pixel, the left pixel first. Brightness is measured from a middle gray: a bar that points down is darker.](figure:one_given)

This is a fit with one unknown, $g\,a \approx b$. The part of the patch that the pattern explains is the projection of $b$ onto $a$, and the leftover is the patch that you compare.

## One matrix for every patch

A matcher takes the same pattern out of thousands of patches. So it builds one matrix $P$, from $a$ alone, for which $P\,b$ is the projection of $b$ onto $a$, **for every patch $b$**. This is the **projection matrix** onto the line of $a$.

For the constant pattern $(1, 1, 1)$, it puts the mean of the patch into every pixel:

$$
\frac{1}{3}\begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix} \begin{bmatrix} 5 \\ 2 \\ 2 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \\ 3 \end{bmatrix}
$$

![The patch $(5, 2, 2)$ is its mean in every pixel (green) plus the leftover (purple).](figure:mean_example)

Your pattern is not constant, so your $P$ is another matrix.

## What to submit

- $P$, for your pattern: three rows of three boxes, entry by entry as you would write it on paper.
- The leftover $b - P\,b$: the left pixel in the top box.

<!-- hints -->
What does $P$ do to the patch $(1, 0, 0)$?
<!-- /hints -->

## Note

A check before you send: $P\,a$ must give $a$ back.
