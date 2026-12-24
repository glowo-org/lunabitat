---
title: The line
kind: answer
fields: [line, sse]
label_line: "The least-squares line $y = m\,x + q$ through your four points: $m$ in the top box, $q$ in the bottom box"
label_sse: "The sum of the squared leftovers $e_i = y_i - (m\,x_i + q)$ of that line"
---
Your four edge points are {% for q in pts %}$({{ q[0] }}, {{ q[1] }})${{ ", " if not loop.last else "." }}{% endfor %} Their normal equations, from checkpoint 2, are an ordinary system, and elimination solves it:

$$
\begin{aligned} {{ line.system | join(' \\\\ ') }} \end{aligned}
$$

## How good is the fit?

In the column $x_i$ the line is at the row $m\,x_i + q$, the **fitted** value. The leftover is the measured row minus the fitted one:

$$
e_i = y_i - (m\,x_i + q)
$$

It runs **straight along the column**, because the detector chose the column and measured only the row. The sum of the squared leftovers says how good the fit is, and every other line has a larger one.

![A point and a line. The leftover (purple) runs along the column of the point. It is not the distance to the line (gray, dashed), which meets the line at a right angle.](figure:two_distances)

## What to submit

- The least-squares line: $m$ in the top box, $q$ in the bottom box.
- The sum of its four squared leftovers: one number.
