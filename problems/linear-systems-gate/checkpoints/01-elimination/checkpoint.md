---
title: "Elimination: three matches, one row of the warp"
kind: answer
skills: [gaussian-elimination]
fields: [L, row]
label_L: "The matrix $L$ of the factorisation $K = LU$ of $K = {{ K | tex }}$, made without exchanging or rescaling a row: lower triangular with ones on its diagonal, entry by entry as you would write it on paper"
label_row: "The {{ 'first' if which == 'x' else 'second' }} row of the warp $G$, the solution of $K r = {{ rhs | tex }}$: ${{ 'a' if which == 'x' else 'c' }}$ in the top box, ${{ 'b' if which == 'x' else 'd' }}$ in the middle, ${{ 't_x' if which == 'x' else 't_y' }}$ in the bottom"
---
A matcher has found three points of a source image again in an output image:

$$
({{ src[0] | join(", ") }}) \longmapsto ({{ dst[0] | join(", ") }}) \qquad ({{ src[1] | join(", ") }}) \longmapsto ({{ dst[1] | join(", ") }}) \qquad ({{ src[2] | join(", ") }}) \longmapsto ({{ dst[2] | join(", ") }})
$$

![Left: the three source points, 1 to 3. Right: the points where they land in the output, 1′ to 3′. Each panel has its own scale.](figure:your_matches)

One affine warp makes all three moves. It sends the point $(x, y)$ of the source to the point $(x', y')$ of the output with

$$
x' = a\,x + b\,y + t_x \qquad y' = c\,x + d\,y + t_y
$$

and keeps its six numbers in a matrix:

$$
G = \begin{bmatrix} a & b & t_x \\ c & d & t_y \end{bmatrix}
$$

{% if which == "x" -%}
The $x'$ of the three matches give three equations for the first row of $G$:

$$
K \begin{bmatrix} a \\ b \\ t_x \end{bmatrix} = {{ rhs | tex }} \qquad K = {{ K | tex }}
$$
{%- else -%}
The $y'$ of the three matches give three equations for the second row of $G$:

$$
K \begin{bmatrix} c \\ d \\ t_y \end{bmatrix} = {{ rhs | tex }} \qquad K = {{ K | tex }}
$$
{%- endif %}

The matrix $K$ is a product $K = L\,U$, made **without exchanging or rescaling a row**: $L$ is lower triangular with ones on its diagonal, and $U$ is upper triangular.

## What to submit

- $L$, entry by entry as you would write it on paper. Fill every box, zeros and ones too. $U$ stays on your paper.
- The {{ "first" if which == "x" else "second" }} row of $G$: ${{ "a" if which == "x" else "c" }}$ in the top box, ${{ "b" if which == "x" else "d" }}$ in the middle, ${{ "t_x" if which == "x" else "t_y" }}$ in the bottom.
