---
title: A triangle in space
kind: answer
fields: [n, area]
label_n: "The unit normal $n$ of the triangle for the vertex order ${{ order | join(', ') }}$, with $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ and $C = ({{ C | join(', ') }})$: its $x$, $y$, $z$ entries from top to bottom"
label_area: "The area of the triangle $ABC$"
---
Two arrows $a$ and $b$ that leave the same point span a parallelogram. The **cross product** $a \times b$ is a third arrow, which stands straight up from that parallelogram:

$$
a \times b = \begin{bmatrix} a_2 b_3 - a_3 b_2 \\ a_3 b_1 - a_1 b_3 \\ a_1 b_2 - a_2 b_1 \end{bmatrix}
\qquad \qquad
\begin{bmatrix} 1 \\ 2 \\ 0 \end{bmatrix} \times \begin{bmatrix} 0 \\ 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 2 \cdot 1 - 0 \cdot 2 \\ 0 \cdot 0 - 1 \cdot 1 \\ 1 \cdot 2 - 2 \cdot 0 \end{bmatrix} = \begin{bmatrix} 2 \\ -1 \\ 2 \end{bmatrix}
$$

![The example: $a = (1, 2, 0)$ and $b = (0, 2, 1)$, their parallelogram (purple), and $a \times b = (2, -1, 2)$ standing on it. Swap the two and you get $b \times a$ (dashed).](figure:cross_example)

- **It is perpendicular to $a$ and to $b$.** So its dot product with each of them is 0. Check this every time: it catches the usual slip, a wrong sign in the middle entry.
- **Its length is an area**: $\lVert a \times b \rVert$ is the area of the parallelogram.
- **Its direction depends on the order.** Look down from the tip of $a \times b$, and the short turn from $a$ to $b$ goes counter-clockwise. Swap the two and you get the other side: $b \times a = -(a \times b)$.

The third property is the **right-hand rule**. It holds in a right-handed frame, as here: draw $x$ to the right and $y$ up on a sheet of paper, and $z$ points out of the paper, towards you.

## The normal of a triangle

A 3D model keeps a surface as many triangles, and each one says which way it faces by the order of its vertices. For the vertex order $X, Y, Z$, cross the two edges that leave $X$, in that order, and scale the result to length 1. That is the **unit normal** of the triangle:

$$
n = \frac{(Y - X) \times (Z - X)}{\lVert (Y - X) \times (Z - X) \rVert}
$$

## Your triangle

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }})
$$

Your vertex order is **${{ order | join(', ') }}$**, so $X = {{ order[0] }}$, $Y = {{ order[1] }}$ and $Z = {{ order[2] }}$.

![Your triangle. The blue and orange arrows are the two edges that leave ${{ order[0] }}$: ${{ order[1] }} - {{ order[0] }}$ and ${{ order[2] }} - {{ order[0] }}$.](figure:your_triangle)

## What to submit

- The unit normal $n$ of the triangle for the vertex order ${{ order | join(', ') }}$: its $x$, $y$ and $z$ entries, from top to bottom. The sign counts: $-n$ is the normal of the other face.
- The area of the triangle: one number.

You may type exact forms, such as `2/3` or `sqrt(2)`.
