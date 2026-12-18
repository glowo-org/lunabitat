---
title: The normal equations
kind: answer
fields: [N, r]
label_N: "$A^\top A$ for your four points, where row $i$ of $A$ is $(x_i, 1)$"
label_r: "$A^\top b$, where $b$ holds your four $y_i$: the first entry in the top box, the second in the bottom box"
---
## Four edge points

A camera looks at a road. An edge detector goes down four columns of the image. In each column $x_i$ it reports the row $y_i$ where it meets the edge of a lane marking:

{% for q in pts -%}
- in column $x = {{ q[0] }}$, the edge is at row $y = {{ q[1] }}${{ ";" if not loop.last else "." }}
{% endfor %}
![Your four edge points in the image, each with its $(x, y)$. Remember that $y$ grows downwards.](figure:edge_points)

The marking is straight, so its edge should be a line

$$
y = m\,x + q
$$

Here $m$ is the slope: how many rows the edge goes down from one column to the next. And $q$ is the intercept: the row where the line crosses the column $x = 0$.

Each point should satisfy $m\,x_i + q = y_i$. Your four points give

$$
\begin{aligned} {{ line.eqs | join(' \\\\ ') }} \end{aligned}
$$

That is four equations for two unknowns. Two points are enough to fix a line, and the other two will not be on it.

## One row per measurement, one column per unknown

Write the equations as one matrix equation, $A\,w = b$. The unknowns go into the vector $w = (m, q)$. Each equation becomes one row of $A$: first the number in front of $m$, then the number in front of $q$, which is 1. The measured rows go into $b$.

Here is a smaller case, with only three points: $(0, 1)$, $(1, 1)$ and $(2, 4)$.

![The three points of the example as a system. The first column of $A$ multiplies $m$ and holds the $x_i$ (blue). The second column multiplies $q$ and holds only ones (orange). The vector $b$ holds the measured $y_i$.](figure:example_system)

Look at $A$ one column at a time, as in *Where the Basis Lands*: $A\,w$ is $m$ times the first column plus $q$ times the second. In checkpoint 1 there was one column, $a$, and all you could do was slide along it. Now there are two columns, and $A\,w$ can be any combination of them. But $b$ has more entries than there are columns, and combinations of two columns do not reach every such vector. So again something is left over:

$$
e = b - A\,w
$$

It has one entry per point, $e_i = y_i - (m\,x_i + q)$: the measured row minus the row of the line in that column.

<!-- page -->

## Orthogonal to every column

In checkpoint 1 the leftover was shortest when it was orthogonal to $a$. With two columns the rule is the same, once for each column:

**The leftover is shortest when it is orthogonal to every column of $A$.**

Here is why. Suppose the leftover still had a part along one of the columns. Then you could change the unknown of that column a little, take that part away, and the leftover would be shorter.

Taking the dot product with every column of $A$ is what $A^\top$ does: the rows of $A^\top$ are the columns of $A$. So the rule reads

$$
A^\top (b - A\,w) = 0
$$

Multiply out, and move the term with $w$ to the other side:

$$
A^\top A\,w = A^\top b
$$

These are the **normal equations**. "Normal" is an old word for "at a right angle". There is one equation for each unknown: two here, however many points there are. With a single column $a$ they are the equation of checkpoint 1, $(a \cdot a)\,g = a \cdot b$.

For the example:

$$
A^\top A = \begin{bmatrix} 0 & 1 & 2 \\ 1 & 1 & 1 \end{bmatrix} \begin{bmatrix} 0 & 1 \\ 1 & 1 \\ 2 & 1 \end{bmatrix} = \begin{bmatrix} 5 & 3 \\ 3 & 3 \end{bmatrix} \qquad A^\top b = \begin{bmatrix} 0 & 1 & 2 \\ 1 & 1 & 1 \end{bmatrix} \begin{bmatrix} 1 \\ 1 \\ 4 \end{bmatrix} = \begin{bmatrix} 9 \\ 6 \end{bmatrix}
$$

Each entry of $A^\top A$ is the dot product of two columns of $A$. The 5 at the top left is the first column with itself: $0^2 + 1^2 + 2^2$. Each entry of $A^\top b$ is a column of $A$ dotted with $b$: the 9 is $0 \cdot 1 + 1 \cdot 1 + 2 \cdot 4$.

## Task

Write down $A$ and $b$ for your four points, with the unknowns in the order $(m, q)$. Then compute the two sides of the normal equations:

1. the matrix $A^\top A$;
2. the vector $A^\top b$.

Do not solve the equations yet.

## What to submit

- $A^\top A$, entry by entry as you would write it on paper: the form shows two rows of two boxes.
- $A^\top b$: its first entry in the top box, its second in the bottom box.

The order $(m, q)$ of the unknowns fixes the order of the columns of $A$, and so the place of every number. The checkpoint passes when both answers are right.
