---
title: "Rank and null space: an estimate that went wrong"
kind: answer
skills: [rank-nullspace]
fields: [kernel, k, one]
label_kernel: "A basis of the null space of {% if case == 'landings' %}$M = {{ second.M | tex }}${% else %}$K = {{ second.K | tex }}${% endif %}: each vector on a row of its own, its three entries separated by spaces"
label_k: "{% if case == 'landings' %}The ${{ 'y' if second.line == 'column' else 'x' }}$ coordinate of the one point that $F = {{ second.F | tex }}$ reaches on the output {{ second.line }} ${{ 'x' if second.line == 'column' else 'y' }} = {{ second.at }}${% else %}The $x'$ that every solution $r$ of $K r = {{ second.xs | tex }}$ gives the point $Q = ({{ second.Q | join(', ') }})$, which is $r \cdot ({{ second.Q | join(', ') }}, 1)${% endif %}"
label_one: "{% if case == 'landings' %}Of the source points that $F$ sends to that point, the one with ${{ second.pin }} = {{ second.pin_value }}$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box{% else %}The solution $r = (a, b, t_x)$ of $K r = {{ second.xs | tex }}$ with ${{ second.pin }} = 0$: $a$ in the top box, $b$ in the middle, $t_x$ in the bottom{% endif %}"
up_to_kernel: span
---
{% if case == "landings" -%}
On the next frame, the matcher returns three other matches, and the warp fitted to them is

$$
F = {{ second.F | tex }}
$$

Read it like $G$: the point $z$ of the source goes to $H z + h$ in the output, with $H$ in the first two columns of $F$ and $h$ in the last.

The loop of checkpoint 3 cannot use this estimate. $H$ has no inverse, so "the point of the source that lands on this pixel" no longer has a single answer.

Take the output point $P = ({{ second.P | join(", ") }})$. Write a point $(x, y)$ of the source as the vector $(x, y, 1)$. $F$ sends it to $P$ exactly when

$$
M \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = 0 \qquad M = \begin{bmatrix} H & h - P \end{bmatrix} = {{ second.M | tex }}
$$

![The output image: the point $P$ and the {{ second.line }} ${{ "x" if second.line == "column" else "y" }} = {{ second.at }}$ (dashed).](figure:your_output)

## What to submit

- A **basis of the null space** of $M$, among all the vectors $(x, y, w)$ with three entries, whatever their $w$. Put every vector on a row of its own, its entries separated by spaces. How many vectors a basis has is part of the answer, and any basis of the right null space passes.
- Most points of the output are reached by no point of the source at all. On the output {{ second.line }} ${{ "x" if second.line == "column" else "y" }} = {{ second.at }}$, exactly one point is reached. Give its ${{ "y" if second.line == "column" else "x" }}$ coordinate.
- Many points of the source are sent to that one point. Give the one with ${{ second.pin }} = {{ second.pin_value }}$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box. Type the coordinate that is given, too.
{%- else -%}
On the next frame, the matcher returns three other matches:

$$
({{ second.src[0] | join(", ") }}) \longmapsto ({{ second.dst[0] | join(", ") }}) \qquad ({{ second.src[1] | join(", ") }}) \longmapsto ({{ second.dst[1] | join(", ") }}) \qquad ({{ second.src[2] | join(", ") }}) \longmapsto ({{ second.dst[2] | join(", ") }})
$$

![Left: the three new source points, 1 to 3, and the source point $Q = ({{ second.Q | join(", ") }})$ (orange). Right: the points where they land in the output, 1′ to 3′.](figure:your_second_matches)

The estimator sets up the system of checkpoint 1 for the first row $r = (a, b, t_x)$ of a warp, with the $x'$ of the three matches on the right:

$$
K r = {{ second.xs | tex }} \qquad K = {{ second.K | tex }}
$$

Then it stops with an error: $K$ is singular. The system has solutions all the same.

## What to submit

- A **basis of the null space** of $K$. Put every vector on a row of its own, its entries separated by spaces. How many vectors a basis has is part of the answer, and any basis of the right null space passes.
- Every solution $r$ of the system gives the source point $Q = ({{ second.Q | join(", ") }})$ the same $x' = a\,x + b\,y + t_x$. Give that $x'$.
- The solution with ${{ second.pin }} = 0$: $a$ in the top box, $b$ in the middle, $t_x$ in the bottom. Type the zero, too.
{%- endif %}
