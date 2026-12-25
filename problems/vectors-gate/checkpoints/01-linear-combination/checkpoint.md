---
title: Linear combination
kind: answer
skills: [linear-combinations]
label_P: "The point $P = A + s\,(B - A) + t\,(C - A)$ for $s = {{ s_tex }}$ and $t = {{ t_tex }}$, with $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ and $C = ({{ C | join(', ') }})$: its $x$, $y$, $z$ coordinates from top to bottom"
label_s: "The coefficient $s$ of $B - A$ in $P = A + s\,(B - A) + t\,(C - A)$, for $P = ({{ P_tex | join(', ') }})$, $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ and $C = ({{ C | join(', ') }})$"
label_t: "The coefficient $t$ of $C - A$ in the same equation"
---
A triangle in space has the vertices

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }})
$$

![Your triangle, with the edges $B - A$ (blue) and $C - A$ (orange) as arrows.{% if mode == "reverse" %} The green point is $P$.{% endif %}](figure:combination_givens)

With the right two numbers $s$ and $t$, you reach any point $P$ of the triangle's plane:

$$
P = A + s\,(B - A) + t\,(C - A)
$$

{% if mode == "forward" -%}
Here $s = {{ s_tex }}$ and $t = {{ t_tex }}$.

## What to submit

The point $P$: its $x$, $y$ and $z$ coordinates, from top to bottom.
{%- else -%}
Here $P = ({{ P_tex | join(', ') }})$, a point of that plane.

## What to submit

The two numbers $s$ and $t$ of this $P$.
{%- endif %}
