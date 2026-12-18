---
title: One unknown
kind: answer
fields: [g, left]
label_g: "The gain $g$ that brings $g\,a$ as close to $b$ as possible, for $a = {{ a | tex }}$ and $b = {{ b | tex }}$"
label_left: "The leftover $b - g\,a$ of that gain: pixel 1 in the top box, pixel 4 in the bottom box"
---
## Two photos that should agree

Two photos of a panorama overlap. Where they overlap, they show the same piece of the scene. But one photo was exposed longer than the other, so it is brighter. Before a stitcher blends the two, it makes them agree: it multiplies one photo by a number, the **gain** $g$. OpenCV's stitcher calls this step gain compensation.

Look at one small patch of the overlap, four pixels, as each photo shows it:

![Your patch in photo 1 and in photo 2. Each cell is one pixel with its brightness. The small numbers in the corners count the pixels, row by row.](figure:two_patches)

The stitcher multiplies photo {{ scaled }} by $g$, so that it matches photo {{ other }}. Write the patch of photo {{ scaled }} as a vector $a$ and the patch of photo {{ other }} as a vector $b$, pixel 1 first:

$$
a = {{ a | tex }} \qquad b = {{ b | tex }}
$$

The numbers are small so that you can work by hand, and the noise is larger than in a real photo. A real photo has values up to 255, and a real overlap has thousands of pixels.

If the two photos differed only by their exposure, one gain would serve every pixel:

$$
g\,a_i = b_i \qquad \text{for } i = 1, 2, 3, 4
$$

These are four equations for one unknown. Pixel $i$ alone asks for the gain $b_i / a_i$. Yours ask for {{ gain.asks }}. Because of noise they do not agree, so no gain solves all four equations.

![Each pixel as a point: its brightness in photo {{ scaled }} across, its brightness in photo {{ other }} up. The number next to a point is the number of its pixel. If one gain served all four pixels, the points would lie on one line through the origin.](figure:pairs)

<!-- page -->

## The leftover, and the best gain

Choose any gain $g$. At pixel $i$ it misses by

$$
e_i = b_i - g\,a_i
$$

This is the **leftover** of pixel $i$. For the whole patch the leftovers form a vector, $e = b - g\,a$. No gain makes $e$ zero. Least squares takes the gain that makes $e$ as **short** as possible. The length of $e$ is smallest when the sum of its squared entries is smallest:

$$
e_1^2 + e_2^2 + e_3^2 + e_4^2
$$

Which gain is that? Look at a patch of only two pixels, because its vectors can be drawn: $a = (2, 1)$ and $b = (5, 5)$.

![A patch of two pixels: $a = (2, 1)$ and $b = (5, 5)$. Every multiple $g\,a$ lies on the gray line through $a$. Three multiples are marked, and from each one an arrow leads to $b$: that arrow is the leftover $b - g\,a$. The purple arrow is the shortest of them. It leaves the line at a right angle.](figure:shortest_leftover)

When $g$ changes, the point $g\,a$ slides along the line through $a$. The leftover is the arrow from that point to $b$. You know from *Along the Line and Away from It* which point of a line is nearest to $b$: the foot of the perpendicular. So the best gain is the one whose leftover is **orthogonal** to $a$:

$$
a \cdot (b - g\,a) = 0
$$

Multiply out: $a \cdot b - g\,(a \cdot a) = 0$. Then solve for $g$:

$$
g = \frac{a \cdot b}{a \cdot a}
$$

For the picture, $a \cdot b = 2 \cdot 5 + 1 \cdot 5 = 15$ and $a \cdot a = 2^2 + 1^2 = 5$, so $g = 3$. Then $g\,a = (6, 3)$, and the leftover is $(5, 5) - (6, 3) = (-1, 2)$. Check the right angle: $(2, 1) \cdot (-1, 2) = -2 + 2 = 0$.

Nothing in this argument needs two pixels. Your vectors have four entries and cannot be drawn, but the dot products work in the same way.

## Task

Your patch gives

$$
a = {{ a | tex }} \qquad b = {{ b | tex }}
$$

1. Find the gain $g$ that makes the leftover $b - g\,a$ as short as possible.
2. Find that leftover.

## What to submit

- The gain $g$: a whole number or a fraction.
- The leftover vector $b - g\,a$: pixel 1 in the top box, pixel 4 in the bottom box. Mind the order of the subtraction: $b$ minus $g\,a$, the measured value minus the fitted one.

The checkpoint passes when both are right.
