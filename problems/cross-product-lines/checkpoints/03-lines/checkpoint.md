---
title: Lines in a picture
kind: answer
label_line: "{% if mode == 'join_first' %}The line $l$ through the pixels $P = ({{ P | join(', ') }})$ and $Q = ({{ Q | join(', ') }})${% else %}The line $l$ through $X$ and the pixel $R = ({{ R | join(', ') }})${% endif %}, as its vector $(a, b, c)$ from top to bottom. Any nonzero multiple passes"
label_point: "{% if mode == 'join_first' %}The pixel where $l$ meets the line $m$ (${{ eq_m }}$){% else %}The pixel $X$ where the lines $m$ (${{ eq_m }}$) and $k$ (${{ eq_k }}$) meet{% endif %}, with $x$ in the top box and $y$ in the bottom box"
label_far: "$m \times n$ for the lines $m$ (${{ eq_m }}$) and $n$ (${{ eq_n }}$), its three entries from top to bottom. Any nonzero multiple passes"
up_to_line: scale
up_to_far: scale
---
## Three numbers for a pixel, three for a line

A straight line in an image is the set of pixels $(x, y)$ with $a x + b y + c = 0$. Write the line as the vector $l = (a, b, c)$, and the pixel in [homogeneous coordinates](concept:homogeneous-coordinates), as $p = (x, y, 1)$. Then the equation is a dot product,

$$
l \cdot p = a x + b y + c
$$

and **the pixel lies on the line exactly when $l \cdot p = 0$**.

Every nonzero multiple of a vector, negative ones included, stands for the same line or the same pixel. To read the pixel, divide by the last entry: $(6, 4, 2)$ is the pixel $(3, 2)$.

## Your lines

{% if mode == "join_first" -%}
Two pixels and two lines are given. The line $m$ is ${{ eq_m }}$, and the line $n$ is ${{ eq_n }}$:

$$
P = ({{ P | join(', ') }}) \qquad Q = ({{ Q | join(', ') }}) \qquad m = {{ line_m | tex }} \qquad n = {{ line_n | tex }}
$$
{%- else -%}
Three lines and a pixel are given. The line $m$ is ${{ eq_m }}$, the line $k$ is ${{ eq_k }}$, and the line $n$ is ${{ eq_n }}$:

$$
m = {{ line_m | tex }} \qquad k = {{ line_k | tex }} \qquad n = {{ line_n | tex }} \qquad R = ({{ R | join(', ') }})
$$
{%- endif %}

![Your lines and {% if mode == "join_first" %}pixels{% else %}pixel{% endif %} on the screen, $y$ down. The gray square is the picture, pixels 0 to 9. The line $n$ is dashed.](figure:your_lines)

The lines $m$ and $n$ have no pixel in common, and yet the cross product $m \times n$ exists.

## What to submit

{% if mode == "join_first" -%}
- The line $l$ through $P$ and $Q$: its vector $(a, b, c)$, from top to bottom. Any nonzero multiple of it passes.
- The pixel where $l$ meets $m$: $x$ in the top box, $y$ in the bottom box.
{%- else -%}
- The pixel $X$ where $m$ and $k$ meet: $x$ in the top box, $y$ in the bottom box.
- The line $l$ through $X$ and $R$: its vector $(a, b, c)$, from top to bottom. Any nonzero multiple of it passes.
{%- endif %}
- $m \times n$: its three entries, from top to bottom. Here too, any nonzero multiple passes.

The point where two lines meet does not have to be a whole pixel, or lie inside the picture: its coordinates may be fractions, or negative.

{% if mode == "join_first" -%}
<!-- hints -->
$P$ and $Q$ both lie on $l$: which two dot products are 0?

<!-- hint -->
The pixel on both $l$ and $m$: the same idea?
<!-- /hints -->
{%- else -%}
<!-- hints -->
$X$ lies on both $m$ and $k$: which two dot products are 0?

<!-- hint -->
The line through $X$ and $R$: the same idea again?
<!-- /hints -->
{%- endif %}

## Note

School algebra finds the line and the pixel. But each of them is also a single cross product: work out which one, and why, before you submit.

{% if mode == "join_first" -%}
You need $l$ again for the second answer, and any multiple of it will do: if its entries share a factor, you may divide it out first.
{%- else -%}
You need $X$ again for the line $l$, as a vector with three entries, and any multiple of it will do: you may go on without dividing.
{%- endif %}
