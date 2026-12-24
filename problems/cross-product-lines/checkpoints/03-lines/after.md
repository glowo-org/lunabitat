## "Lies on" means "perpendicular to"

The line $l$ through two pixels $p$ and $q$ has $l \cdot p = 0$ and $l \cdot q = 0$. So the vector $l$ is perpendicular to both, and the cross product gives you exactly that. A pixel $x$ on two lines $l$ and $m$ is perpendicular to both of them in the same way:

$$
l = p \times q \qquad \qquad x = l \times m
$$

{% if mode == "join_first" -%}
With your numbers, $P$ and $Q$ give the line ${{ eq_line }}$:

$$
p \times q = {{ P_h | tex }} \times {{ Q_h | tex }} = {{ line_raw | tex }}{% if line_small %} = {{ line_factor }} {{ line_small | tex }}{% endif %}
$$

Cross it with $m$, and you get the point where the two lines meet:

$$
l \times m = {{ line_raw | tex }} \times {{ line_m | tex }} = {{ meet_raw | tex }}
$$

Divide by the last entry, ${{ meet_raw[2] }}$, and you read the pixel ${{ meet_tex }}$.
{%- else -%}
With your numbers, the lines $m$ and $k$ give the point where they meet:

$$
m \times k = {{ line_m | tex }} \times {{ line_k | tex }} = {{ meet_raw | tex }}
$$

Divide by the last entry, ${{ meet_raw[2] }}$, and you read the pixel $X = {{ meet_tex }}$. Cross the same vector, not divided, with $R$, and you get the line ${{ eq_line }}$:

$$
{{ meet_raw | tex }} \times {{ R_h | tex }} = {{ line_raw | tex }}{% if line_small %} = {{ line_factor }} {{ line_small | tex }}{% endif %}
$$
{%- endif %}

![Your lines again, with the line $l$ (green) and the pixel {% if mode == "join_first" %}where $l$ meets $m${% else %}$X$ where $m$ meets $k${% endif %} (green dot). The gray square is the picture.](figure:your_answer)

The slip is to forget the division: the first two entries of a vector that ends in ${{ meet_raw[2] }}$ are not the pixel. The order of the factors does not matter here. Swapping them only multiplies the result by $-1$, and that is the same line or the same pixel.

## When the last entry is 0

$$
m \times n = {{ far_raw | tex }}{% if far_factor != 1 %} = {{ far_factor }} {{ (direction + [0]) | tex }}{% endif %}
$$

There is nothing to divide by: $m$ and $n$ are parallel, and no pixel lies on both. What is left, $({{ direction | join(', ') }})$, is the direction of the two lines: a line $a x + b y + c = 0$ runs along $(b, -a)$. Such a vector is called a **point at infinity**.

![The lines $m$ and $n$ run side by side. The green arrows point along both, in the direction $({{ direction | join(', ') }})$ that $m \times n$ gives.](figure:parallel)

In a photograph taken along a straight railway track, the two rails run together, and the pixel where they would meet is their **vanishing point**. Click two pixels on each rail, and $(p_1 \times p_2) \times (p_3 \times p_4)$ is that point. If the rails are parallel in the photograph too, it ends in 0 and gives their direction, so the code needs no special case.

So one operation answered every question of this problem. The cross product is perpendicular to its two factors, its length is an area, and its direction tells you a side.
