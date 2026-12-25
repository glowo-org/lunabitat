---
title: "Column space and rank: what a matrix can reach"
kind: answer
skills: [column-space-and-rank]
fields: [reach, k]
label_reach: "A basis of the column space of {% if case == 'landings' %}$K = {{ third.matrix | tex }}${% else %}$T = {{ third.matrix | tex }}${% endif %}: each vector on a row of its own, its three entries separated by spaces"
label_k: "{% if case == 'landings' %}The one value of $k$ for which $K r = {{ third.rhs | tex }}$ has a solution{% else %}The one value of $k$ for which $T$ reaches the vector $({{ third.at }}, k, 1)$, the point $({{ third.at }}, k)$ of the output{% endif %}"
up_to_reach: span
---
{% if case == "landings" -%}
One frame later, the matcher returns three matches again, but it has lost the $x'$ of the third one. Their source points are

$$
({{ third.src[0] | join(", ") }}) \qquad ({{ third.src[1] | join(", ") }}) \qquad ({{ third.src[2] | join(", ") }})
$$

![The three new source points, 1 to 3.](figure:third_points)

The estimator sets up the system of checkpoint 1 for the first row $r = (a, b, t_x)$ of a warp, with the $x'$ of the three matches on the right. The lost one is the unknown $k$:

$$
K r = {{ third.rhs | tex }} \qquad K = {{ third.matrix | tex }}
$$

The **column space** of $K$ holds every right-hand side that the system can reach: all the vectors $K r$.

## What to submit

- A **basis of the column space** of $K$. Put every vector on a row of its own, its entries separated by spaces. How many vectors a basis has is part of the answer, and any basis of the right space passes.
- The system has a solution for exactly one value of $k$. Give that $k$.
{%- else -%}
One frame later, the estimator returns a warp again. With the row $(0, 0, 1)$ under its two rows, it is the matrix

$$
T = {{ third.matrix | tex }}
$$

which sends the vector $(x, y, 1)$ of a source point to the vector $(x', y', 1)$ of its output point.

![The output image, and its column $x = {{ third.at }}$ (dashed).](figure:third_column)

The **column space** of $T$ holds every vector that $T$ can reach: all the vectors $T v$, for $v$ any vector with three entries.

## What to submit

- A **basis of the column space** of $T$. Put every vector on a row of its own, its entries separated by spaces. How many vectors a basis has is part of the answer, and any basis of the right space passes.
- $T$ reaches the vector $({{ third.at }}, k, 1)$, a point of the output column $x = {{ third.at }}$, for exactly one value of $k$. Give that $k$.
{%- endif %}
