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

A straight line in an image is the set of pixels $(x, y)$ with

$$
a x + b y + c = 0
$$

Three numbers describe it, so write the line as a vector: $l = (a, b, c)$. Now give each pixel a third entry too, a 1: the pixel $(x, y)$ becomes $p = (x, y, 1)$. Then the equation of the line is a dot product,

$$
l \cdot p = a x + b y + c
$$

and **the pixel lies on the line exactly when $l \cdot p = 0$**.

These are **homogeneous coordinates**. In them, every nonzero multiple of a vector, negative ones included, stands for the same line or the same pixel.

- $(2a, 2b, 2c)$ is the same line as $(a, b, c)$: an equation multiplied by 2 has the same solutions.
- $(2x, 2y, 2)$ lies on exactly the lines that $(x, y, 1)$ lies on, so it stands for the same pixel. To read the pixel from a vector $(X, Y, W)$, divide by the last entry: the pixel is $\left(\tfrac{X}{W}, \tfrac{Y}{W}\right)$.

You can see why in space. Put the picture on the plane $z = 1$, so that the pixel $(x, y)$ sits at the point $(x, y, 1)$. Every multiple of that vector lies on one ray from the origin, and the ray meets the picture at that one pixel.

![The pixel $(2, 1)$ sits at $(2, 1, 1)$ on the plane $z = 1$. The point $(4, 2, 2)$ lies on the same ray from the origin, so it stands for the same pixel.](figure:ray)

## Join and meet

The cross product of two vectors is perpendicular to both: its dot product with each of them is 0. In homogeneous coordinates, "the dot product is 0" means "lies on". So:

- **The line through two pixels** $p$ and $q$ is $l = p \times q$. Indeed, $l \cdot p = 0$ and $l \cdot q = 0$: both pixels lie on it.
- **The pixel on two lines** $l$ and $m$ is $x = l \times m$. Indeed, $l \cdot x = 0$ and $m \cdot x = 0$: it lies on both. A cross product does not usually end in 1, so you see the pixel only after you divide by the last entry.

![The pixels $p = (1, 2, 1)$ and $q = (3, 3, 1)$ of the example below, with their rays. The two rays span a plane through the origin (purple), and $l = p \times q$ is perpendicular to it. That plane cuts the picture along the line through the two pixels (green).](figure:join_in_space)

## Your lines

As in checkpoint 2, a pixel is $(x, y)$ with $x$ to the right and $y$ down, but no answer here depends on which way $y$ points. A point where two lines meet does not have to be a whole pixel, or lie inside the picture: its coordinates may be fractions, or negative.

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

## Task

{% if mode == "join_first" -%}
1. Find the line $l$ through $P$ and $Q$.
2. Find the pixel where $l$ meets $m$.
{%- else -%}
1. Find the pixel $X$ where $m$ and $k$ meet.
2. Find the line $l$ through $X$ and $R$.
{%- endif %}
3. Compute $m \times n$.

## What to submit

{% if mode == "join_first" -%}
- The line $l$: its vector $(a, b, c)$, from top to bottom. Any nonzero multiple of it passes.
- The pixel where $l$ meets $m$: $x$ in the top box, $y$ in the bottom box.
{%- else -%}
- The pixel $X$: $x$ in the top box, $y$ in the bottom box.
- The line $l$: its vector $(a, b, c)$, from top to bottom. Any nonzero multiple of it passes.
{%- endif %}
- $m \times n$: its three entries, from top to bottom. Here too, any nonzero multiple passes.

## Example

Other numbers. The line through $P = (1, 2)$ and $Q = (3, 3)$ is

$$
\begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} \times \begin{bmatrix} 3 \\ 3 \\ 1 \end{bmatrix} = \begin{bmatrix} 2 \cdot 1 - 1 \cdot 3 \\ 1 \cdot 3 - 1 \cdot 1 \\ 1 \cdot 3 - 2 \cdot 3 \end{bmatrix} = \begin{bmatrix} -1 \\ 2 \\ -3 \end{bmatrix}
$$

which is the line $-x + 2y - 3 = 0$. Check: $-1 + 4 - 3 = 0$ for $P$, and $-3 + 6 - 3 = 0$ for $Q$. This line meets the line $x + y - 9 = 0$ at

$$
\begin{bmatrix} -1 \\ 2 \\ -3 \end{bmatrix} \times \begin{bmatrix} 1 \\ 1 \\ -9 \end{bmatrix} = \begin{bmatrix} -15 \\ -12 \\ -3 \end{bmatrix}
$$

Divide by $-3$, and you get the pixel $(5, 4)$. Check: $-5 + 8 - 3 = 0$ and $5 + 4 - 9 = 0$.

## Note

{% if mode == "join_first" -%}
Any multiple of $l$ works in the second cross product: if the entries of $p \times q$ share a factor, you may divide it out first.
{%- else -%}
For the line through $X$ and $R$, you need $X$ as a vector with three entries. The cross product $m \times k$ is one already, before any division: every multiple of it stands for the same pixel.
{%- endif %}
