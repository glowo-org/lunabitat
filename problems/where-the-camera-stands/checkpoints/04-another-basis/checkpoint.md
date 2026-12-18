---
title: A patch in another basis
kind: answer
fields: [c, rebuilt, error]
label_c: "The coordinates of the patch $x = {{ patch.x | tex }}$ in the basis $h_1 = \tfrac12\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, $h_2 = \tfrac12\begin{bmatrix} 1 & -1 \\ 1 & -1 \end{bmatrix}$, $h_3 = \tfrac12\begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$, $h_4 = \tfrac12\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$: $c_1$ in the top box, then $c_2$, $c_3$, and $c_4$ in the bottom box"
label_rebuilt: "The patch built from the two coordinates of largest size alone, with the other two set to zero: its four pixels, placed as in the patch"
label_error: "The length of the difference between $x$ and that patch (the root of the sum of the four squared differences of pixels): exact, written like sqrt(7)"
---
## Four patterns

Leave the cameras for a moment, and take a patch of an image: two rows of two pixels. It is four numbers, so it is a vector with four entries that is written as a square, like the small photos of *A Grid of Your Own*. You add two patches pixel by pixel. Their dot product is taken pixel by pixel too: multiply the two top left pixels, the two top right pixels and so on, and add the four products.

The usual way to describe a patch is one pixel at a time. Here is another basis for the same patches, made of four patterns:

![The four patterns. Every entry is $\tfrac12$ or $-\tfrac12$; a light cell is positive and a dark cell is negative.](figure:four_patterns)

Check two things on them.

Every pattern has length 1: its four entries are $\pm\tfrac12$, so the squares add up to $4 \cdot \tfrac14 = 1$.

Any two patterns stand at a right angle. For example $h_1 \cdot h_2 = \tfrac14 - \tfrac14 + \tfrac14 - \tfrac14 = 0$: the two agree in sign on two pixels and disagree on the other two. It is the same for every pair.

So the four patterns are an **orthonormal basis** of the space of patches.

## Coordinates without solving

The coordinates of a patch $x$ in this basis are the four numbers with

$$
x = c_1\,h_1 + c_2\,h_2 + c_3\,h_3 + c_4\,h_4
$$

In *A Grid of Your Own* a recipe like this meant a system of equations, and elimination. Here take the dot product of both sides with $h_2$. On the right, three of the four terms vanish, because $h_2$ stands at a right angle to the other patterns. And $h_2 \cdot h_2 = 1$. What is left is

$$
h_2 \cdot x = c_2
$$

It is the same for each pattern. **In an orthonormal basis, every coordinate is a dot product with its basis vector.** This is the shortcut that failed on the slanted board.

For example, take the patch with the top row $9,\ 3$ and the bottom row $4,\ 2$:

$$
\begin{aligned} c_1 &= \tfrac12\,(9 + 3 + 4 + 2) = 9 \\ c_2 &= \tfrac12\,(9 - 3 + 4 - 2) = 4 \\ c_3 &= \tfrac12\,(9 + 3 - 4 - 2) = 3 \\ c_4 &= \tfrac12\,(9 - 3 - 4 + 2) = 2 \end{aligned}
$$

![The example patch as its recipe: 9 of the flat pattern, 4 of left–right, 3 of top–bottom and 2 of the checker. Add the four squares pixel by pixel and you get the patch.](figure:example_recipe)

Each coordinate says something about the patch. $c_1$ is its overall brightness: twice the mean of the four pixels. $c_2$ compares the left column with the right column, $c_3$ the top row with the bottom row, and $c_4$ one diagonal with the other.

<!-- page -->

## Keeping less

The four coordinates hold the same information as the four pixels. The reason to change the basis is that the coordinates are not equally important. In a patch of a real photo, a few are large and the others are close to zero. So a program can store the large ones only, and build the patch from those. JPEG does this with patches of eight by eight pixels and 64 patterns, and its patterns are an orthonormal basis as well.

Something is lost on the way. A fair measure of the loss is the length of the difference between the true patch and the one that was built.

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

## Note

Compute the length of part 3 from the four pixels once. Then look at the two coordinates that you set to zero.
