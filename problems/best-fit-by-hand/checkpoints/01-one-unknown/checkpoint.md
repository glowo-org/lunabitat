---
title: One unknown
kind: answer
fields: [g, left]
label_g: "The gain $g$ that brings $g\,a$ as close to $b$ as possible, for $a = {{ a | tex }}$ and $b = {{ b | tex }}$"
label_left: "The leftover $b - g\,a$ of that gain: pixel 1 in the top box, pixel 4 in the bottom box"
---
Two photos of a panorama overlap, and there they show the same piece of the scene. But one photo was exposed longer, so it is brighter. Before a stitcher blends the two, it multiplies one of them by a number, the **gain** $g$, to make them agree.

Here is one small patch of the overlap, four pixels, in each photo:

![Your patch in photo 1 and in photo 2. Each cell is one pixel with its brightness. The small numbers in the corners count the pixels.](figure:two_patches)

The stitcher multiplies photo {{ scaled }} by $g$, so that it matches photo {{ other }}. Write the two patches as vectors, pixel 1 first, $a$ from photo {{ scaled }} and $b$ from photo {{ other }}:

$$
a = {{ a | tex }} \qquad b = {{ b | tex }}
$$

One gain should serve every pixel, $g\,a_i = b_i$. But pixel $i$ alone asks for the gain $b_i / a_i$, and yours ask for {{ gain.asks }}. These are four equations for one unknown, and no gain solves them all.

## The shortest leftover

Whatever gain you choose, something is left over at each pixel. Together the leftovers form a vector, $e = b - g\,a$. Least squares takes the gain that makes $e$ as **short** as possible, which means the smallest sum of squares, $e_1^2 + e_2^2 + e_3^2 + e_4^2$.

![A patch of only two pixels, because its vectors can be drawn: $a = (2, 1)$ and $b = (5, 5)$. Every multiple $g\,a$ lies on the gray line. From three of them an arrow leads to $b$: the leftover of that gain. The purple one is the shortest, and it leaves the line at a right angle.](figure:shortest_leftover)

## What to submit

- The gain $g$ that makes the leftover as short as possible: a whole number or a fraction.
- The leftover $b - g\,a$ of that gain, in this order, measured minus fitted: pixel 1 in the top box, pixel 4 in the bottom box.

<!-- hints -->
The right angle in the figure: which dot product is 0?
<!-- /hints -->

## Note

Your vectors have four entries and cannot be drawn. But a right angle is still a dot product of 0.
