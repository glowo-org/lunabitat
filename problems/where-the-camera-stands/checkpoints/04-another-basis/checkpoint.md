---
title: A patch in another basis
kind: answer
fields: [c, rebuilt, error]
label_c: "The coordinates of the patch $x = {{ patch.x | tex }}$ in the basis $h_1 = \tfrac12\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, $h_2 = \tfrac12\begin{bmatrix} 1 & -1 \\ 1 & -1 \end{bmatrix}$, $h_3 = \tfrac12\begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$, $h_4 = \tfrac12\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$: $c_1$ in the top box, then $c_2$, $c_3$, and $c_4$ in the bottom box"
label_rebuilt: "The patch built from the two coordinates of largest size alone, with the other two set to zero: its four pixels, placed as in the patch"
label_error: "The length of the difference between $x$ and that patch (the root of the sum of the four squared differences of pixels): exact, written like sqrt(7)"
---
A patch of an image, two rows of two pixels, is a vector with four entries that is written as a square. The dot product of two patches is taken pixel by pixel: multiply the pixels at the same place, and add the four products.

The usual way to describe a patch is one pixel at a time. Here is another basis for the same patches, made of four patterns:

![The four patterns. Every entry is $\tfrac12$ or $-\tfrac12$; a light cell is positive and a dark cell is negative.](figure:four_patterns)

Each pattern has length 1, since $4 \cdot \tfrac14 = 1$. Any two of them stand at a right angle: they agree in sign on two pixels and disagree on the other two, so their dot product is 0. The four patterns are an **orthonormal basis**. The coordinates of a patch $x$ in it are the four numbers with

$$
x = c_1\,h_1 + c_2\,h_2 + c_3\,h_3 + c_4\,h_4
$$

## Keeping less

In a patch of a real photo, a few of these coordinates are large and the others are close to zero. So a program can store the large ones only, and build the patch from those. JPEG does this, with blocks of eight by eight pixels and 64 patterns. The loss is the length of the difference between the true patch and the one that was built.

## Your patch

$$
x = {{ patch.x | tex }}
$$

![Your patch. A larger number is a brighter pixel.](figure:your_patch)

## Task

1. Find the coordinates $c_1$, $c_2$, $c_3$, $c_4$ of your patch in the basis of the four patterns.
2. Keep the two coordinates of largest size, set the other two to zero, and build the patch that these give. The size of a coordinate is its absolute value: $-5$ is larger in size than $3$.
3. Take the difference between your patch and the patch of part 2, pixel by pixel, and find its length: the root of the sum of the four squares.

## What to submit

- The coordinates: $c_1$ in the top box, then $c_2$, $c_3$, and $c_4$ in the bottom box.
- The patch of part 2: its four pixels, placed as in your patch. A pixel may come out as a half: type it as `2.5` or `5/2`.
- The length: exact, as a whole number or written like `sqrt(7)`.

<!-- hints -->
Length 1, right angles: a shortcut for $c_1$?
<!-- /hints -->

## Note

Compute the length of part 3 from the four pixels once, then look at the two coordinates that you set to zero.
