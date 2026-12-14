---
title: Linear combination
kind: answer
label_P: "The point $P = A + s\,(B - A) + t\,(C - A)$ for $s = {{ s_tex }}$ and $t = {{ t_tex }}$, with $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ and $C = ({{ C | join(', ') }})$: its $x$, $y$, $z$ coordinates from top to bottom"
label_s: "The coefficient $s$ of $B - A$ in $P = A + s\,(B - A) + t\,(C - A)$, for $P = ({{ P_tex | join(', ') }})$, $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ and $C = ({{ C | join(', ') }})$"
label_t: "The coefficient $t$ of $C - A$ in the same equation"
---
A triangle in space has the vertices

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }})
$$

Every point $P$ of its plane is reached from $A$ along the two edges that leave $A$, with two numbers $s$ and $t$:

$$
P = A + s\,(B - A) + t\,(C - A)
$$

{% if mode == "forward" -%}
Here $s = {{ s_tex }}$ and $t = {{ t_tex }}$.

## What to submit

The point $P$: its $x$, $y$ and $z$ coordinates, from top to bottom.
{%- else -%}
The point $P = ({{ P_tex | join(', ') }})$ lies in that plane.

## What to submit

The numbers $s$ and $t$ of this $P$: $s$ is the coefficient of $B - A$, and $t$ the coefficient of $C - A$.
{%- endif %}
