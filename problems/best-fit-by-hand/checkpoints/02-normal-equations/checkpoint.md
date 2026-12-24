---
title: The normal equations
kind: answer
fields: [N, r]
label_N: "$A^\top A$ for your four points, where row $i$ of $A$ is $(x_i, 1)$"
label_r: "$A^\top b$, where $b$ holds your four $y_i$: the first entry in the top box, the second in the bottom box"
---
An edge detector goes down four columns of a road image. In each column $x_i$ it reports the row $y_i$ where it meets the edge of a lane marking:

![Your four edge points in the image, each with its $(x, y)$: $x$ to the right, $y$ **down**.](figure:edge_points)

The edge should be a line $y = m\,x + q$, with the slope $m$ and the intercept $q$, the row where the line crosses the column $x = 0$. Each point gives one equation, $m\,x_i + q = y_i$. That is four equations for two unknowns, and no line solves them all.

## One row per measurement, one column per unknown

Write the equations as one matrix equation $A\,w = b$, with the unknowns in the vector $w = (m, q)$. Row $i$ of $A$ is then $(x_i, 1)$, because the equation is $x_i\,m + 1\,q = y_i$:

![A smaller case, the three points $(0, 1)$, $(1, 1)$ and $(2, 4)$. The first column of $A$ multiplies $m$ and holds the $x_i$ (blue). The second multiplies $q$ and holds only ones (orange). The vector $b$ holds the measured $y_i$.](figure:example_system)

The leftover is $e = b - A\,w$, with one entry per point. In checkpoint 1 there was one column, $a$, and the shortest leftover was orthogonal to it. With more columns the rule is the same:

**The leftover is shortest when it is orthogonal to every column of $A$.**

The rows of $A^\top$ are the columns of $A$, so $A^\top$ takes all these dot products at once: $A^\top (b - A\,w) = 0$. Multiply out, and you have the **normal equations** ("normal" is an old word for "at a right angle"):

$$
A^\top A\,w = A^\top b
$$

## What to submit

The two sides of the normal equations for your four points, with the unknowns in the order $(m, q)$. Do not solve them yet.

- $A^\top A$, entry by entry as you would write it on paper.
- $A^\top b$: its first entry in the top box, its second in the bottom box.
