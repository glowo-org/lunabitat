---
title: The line
kind: answer
fields: [line, sse]
label_line: "The least-squares line $y = m\,x + q$ through your four points: $m$ in the top box, $q$ in the bottom box"
label_sse: "The sum of the squared leftovers $e_i = y_i - (m\,x_i + q)$ of that line"
---
## Solve the normal equations

Your four edge points are {% for q in pts %}$({{ q[0] }}, {{ q[1] }})${{ ", " if not loop.last else "." }}{% endfor %} Their normal equations, from checkpoint 2:

$$
\begin{aligned} {{ line.system | join(' \\\\ ') }} \end{aligned}
$$

![Your four edge points again. The line is for you to find.](figure:edge_points)

This is an ordinary system of two equations, and elimination solves it as in *Three Matches, One Affine Map*. The example of checkpoint 2 had

$$
\begin{aligned} 5m + 3q &= 9 \\ 3m + 3q &= 6 \end{aligned}
$$

Subtract the second equation from the first: $2m = 3$, so $m = \tfrac{3}{2}$. Put this into the second equation: $3q = 6 - \tfrac{9}{2} = \tfrac{3}{2}$, so $q = \tfrac{1}{2}$. The best line through $(0, 1)$, $(1, 1)$ and $(2, 4)$ is $y = \tfrac{3}{2}x + \tfrac{1}{2}$.

You may eliminate in any order. Choose the one that keeps your numbers small.

## How good is the fit?

In every column the line has a row, $m\,x_i + q$. This is the **fitted** value. The leftover is the measured row minus the fitted one. For the example:

- in column 0 the line is at $\tfrac{1}{2}$ and the point at 1: the leftover is $\tfrac{1}{2}$;
- in column 1 the line is at 2 and the point at 1: the leftover is $-1$;
- in column 2 the line is at $\tfrac{7}{2}$ and the point at 4: the leftover is $\tfrac{1}{2}$.

The sum of the squared leftovers is $\tfrac{1}{4} + 1 + \tfrac{1}{4} = \tfrac{3}{2}$. This is the number that least squares makes small. Every other line leaves these three points a larger sum.

A leftover is measured **straight along the column**: only in $y$. It is not the distance from the point to the line. That distance is measured at a right angle to the line, and it is shorter.

![A point and a line. The leftover (purple) runs along the column of the point, from the line to the point. The distance to the line (gray, dashed) meets the line at a right angle.](figure:two_distances)

This fits the way the points were made. The detector chose the column and measured the row, so the error is in $y$.

## Task

1. Solve your normal equations for $m$ and $q$.
2. Work out the four leftovers $e_i = y_i - (m\,x_i + q)$ of your line, square them, and add them up.

## What to submit

- The line: $m$ in the top box, $q$ in the bottom box.
- The sum of the squared leftovers: one number.

The checkpoint passes when both are right.
