---
title: A line through noisy points
kind: answer
fields: [line, sums]
up_to_line: sign
label_line: "The line with the smallest sum of squared distances from your four points, as $(a, b, c)$ with $a^2 + b^2 = 1$: $a$ in the top box, $c$ in the bottom box. Type a root as `2/sqrt(31)`"
label_sums: "The sum of the squared distances of your four points, over all lines through $\bar P$: the smallest in the top box, the largest in the bottom box"
---
Start with a smaller case of the same question, where the unknown has only two entries. An edge detector has marked four pixels along one lane marking:

$$
P_1 = ({{ pts[0] | join(', ') }}), \quad P_2 = ({{ pts[1] | join(', ') }}), \quad P_3 = ({{ pts[2] | join(', ') }}), \quad P_4 = ({{ pts[3] | join(', ') }})
$$

![Your four edge points in the image, $y$ down. The hollow point is their centroid $\bar P$.](figure:edge_points)

The marking is straight, so the four points should lie on one line. They almost do. *The Line Nobody Is On* measured how far a point is from a line along its column. Here you measure the **distance** itself, at a right angle to the line. That treats $x$ and $y$ alike, and it works for a marking that runs in any direction, straight down the image too.

## A line by its unit normal

Write the line as $ax + by + c = 0$ with $a^2 + b^2 = 1$. Then $n = (a, b)$ is a unit vector at a right angle to the line, its **unit normal**. And for any pixel $(x, y)$, the number $ax + by + c$ is the distance of the pixel from the line, with a sign: plus on the side that $n$ points to, minus on the other side.

![The line $\left(\tfrac{5}{13}, \tfrac{12}{13}, -6\right)$ with its unit normal $n$. For the pixel $(4, 7)$: $\tfrac{5}{13} \cdot 4 + \tfrac{12}{13} \cdot 7 - 6 = 2$. For the pixel $(1, 5)$ the same sum is $-1$.](figure:signed_distance)

## Your points

You may use one fact here: the line with the smallest sum of squared distances passes through the **centroid** of the points, the mean of their $x$ and the mean of their $y$. Yours is $\bar P = ({{ e_C | join(', ') }})$. So measure each point from there:

$$
d_i = P_i - \bar P
$$

For a line through $\bar P$ with the unit normal $n$, the distance of $P_i$ is then $n \cdot d_i$. Stack the four $d_i$ as the rows of a matrix $D$, and the vector $Dn$ holds all four distances.

A line through all four points would have $Dn = 0$. Your points allow that for $n = (0, 0)$ only, which is no direction at all.

## Task

1. Find the line that has the smallest sum of squared distances from your four points.
2. Turn a line about $\bar P$, and the sum changes. Find its smallest and its largest value.

## What to submit

- The line as $(a, b, c)$ with $a^2 + b^2 = 1$, in the coordinates of the image: $a$ in the top box, $c$ in the bottom box. Either sign passes, because $(a, b, c)$ and $(-a, -b, -c)$ are the same line. Type an entry with a square root as it is, for example `2/sqrt(31)` or `-45/sqrt(31)`.
- The sum of the four squared distances, over all lines through $\bar P$: its smallest value in the top box, its largest value in the bottom box.

<!-- hints -->
What does $D$ do to the circle of unit vectors $n$?

<!-- hint -->
Which $2 \times 2$ matrix knows every $\lVert Dn \rVert$?
<!-- /hints -->
