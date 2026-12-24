## One arrow stays, one slides

![Your shear on the unit square (dashed): $Se_1$ and $Se_2$ are where $e_1$ and $e_2$ land. The gray arrow is the slide $k$.](figure:basis_slides)

{% if slant.axis == "x" -%}
$e_1$ lies on the $x$ axis, which the shear leaves alone, so it stays at $(1, 0)$. $e_2 = (0, 1)$ has $y = 1$, so it slides by $k$ and lands on $(k, 1)$. Every shear along $x$ has the matrix

$$
\begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}
$$

The end of the stroke, $T = ({{ slant.tip | join(", ") }})$, slides by $k$ times its $y$. To reach the $y$ axis it has to slide by ${{ slant.show.need }}$:
{%- else -%}
$e_2$ lies on the $y$ axis, which the shear leaves alone, so it stays at $(0, 1)$. $e_1 = (1, 0)$ has $x = 1$, so it slides by $k$ and lands on $(1, k)$. Every shear along $y$ has the matrix

$$
\begin{bmatrix} 1 & 0 \\ k & 1 \end{bmatrix}
$$

The end of the baseline, $T = ({{ slant.tip | join(", ") }})$, slides by $k$ times its $x$. To reach the $x$ axis it has to slide by ${{ slant.show.need }}$:
{%- endif %}

$$
k \cdot {{ slant.show.across }} = {{ slant.show.need }} \qquad k = {{ slant.show.k }}
$$

With $Q = {{ slant.show.on_basis }}$, this gives

$$
S = {{ slant.show.S | tex }} \qquad S\,Q = {{ slant.show.image | tex }}
$$

![Left: the writing and $Q$ before the shear. Right: after it, {% if slant.axis == "x" %}the strokes stand upright{% else %}the baseline is level{% endif %}, and $Q$ has moved to $SQ$.](figure:deskew)

{% if slant.axis == "x" -%}
A turn could set the stroke upright too, but it would tilt the baseline. A shear along $x$ changes no $y$ coordinate, so the baseline stays level and every letter keeps its height. That is why slanted writing is sheared before a program reads it.
{%- else -%}
A turn could level the baseline too, but it would tilt the upright strokes. A shear along $y$ changes no $x$ coordinate, so they stay upright and every letter keeps its place along the line. That is why such writing is sheared before a program reads it.
{%- endif %}

## The factor in the other corner

The slip is to put $k$ in the other corner:

$$
{{ slant.show.transposed | tex }}
$$

This is a shear along the ${{ slant.other_axis }}$ axis. Its columns say so: it leaves $e_{{ 2 if slant.axis == "x" else 1 }}$ in place and moves $e_{{ 1 if slant.axis == "x" else 2 }}$. You do not need to memorise which corner holds the factor: ask which basis vector moves, and write its landing point in its column.

It was the same for the turn, the mirror and the scale: where does $e_1$ go, and where does $e_2$ go? Put the two answers side by side, and you have the matrix.
