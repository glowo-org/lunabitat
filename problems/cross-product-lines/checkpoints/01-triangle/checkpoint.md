---
title: A triangle in space
kind: answer
fields: [n, area]
label_n: "The unit normal $n$ of the triangle for the vertex order ${{ order | join(', ') }}$, with $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ and $C = ({{ C | join(', ') }})$: its $x$, $y$, $z$ entries from top to bottom"
label_area: "The area of the triangle $ABC$"
---
Look at two arrows $a$ and $b$ that leave the same point. Together they span a parallelogram. The **cross product** $a \times b$ is a third arrow that stands straight up from that parallelogram.

![The arrows $a = (1, 2, 0)$ and $b = (0, 2, 1)$, the parallelogram they span (purple), and $a \times b = (2, -1, 2)$ standing on it. Swap the two and you get $b \times a$ (dashed), the same arrow pointing the other way.](figure:cross_example)

You compute it from the entries of $a$ and $b$:

$$
a \times b = \begin{bmatrix} a_2 b_3 - a_3 b_2 \\ a_3 b_1 - a_1 b_3 \\ a_1 b_2 - a_2 b_1 \end{bmatrix}
$$

Notice how the indices go round in a circle, $1 \to 2 \to 3 \to 1$. The first entry uses entries 2 and 3 of $a$ and $b$, the second entry uses 3 and 1, and the third uses 1 and 2.

The arrow you get has three properties.

- **It is perpendicular to $a$ and to $b$.** So $(a \times b) \cdot a = 0$ and $(a \times b) \cdot b = 0$. These two dot products check any cross product you compute. They catch the usual slip: a wrong sign in the middle entry.
- **Its length is an area.** $\lVert a \times b \rVert$ is the area of the parallelogram with sides $a$ and $b$. Two parallel arrows span no area, so their cross product is the zero vector.
- **Its direction depends on the order.** Two directions are perpendicular to the parallelogram, one on each side. $a \times b$ is the one that makes this true: look down from the tip of $a \times b$, and the short turn from $a$ to $b$ goes counter-clockwise. Swap the two and you get the other side: $b \times a = -(a \times b)$.

The third property is the **right-hand rule**. It holds in a right-handed frame, the usual one, and the frame of this checkpoint: draw $x$ to the right and $y$ up on a sheet of paper, and $z$ points out of the paper, towards you.

## The normal of a triangle

In graphics and in 3D vision, a surface is a mesh of triangles. Each triangle must say which way it faces, and it says so by the order of its vertices. For the vertex order $X, Y, Z$, take the two edges that leave $X$ and cross them in that order. Then make the result 1 long. That is the **normal** of the triangle:

$$
n = \frac{(Y - X) \times (Z - X)}{\lVert (Y - X) \times (Z - X) \rVert}
$$

Seen from the side that $n$ points to, the vertices $X$, $Y$, $Z$ go round counter-clockwise. And the triangle is half of the parallelogram of its two edges.

## Your triangle

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }})
$$

Your vertex order is **${{ order | join(', ') }}$**, so in the formula above $X = {{ order[0] }}$, $Y = {{ order[1] }}$ and $Z = {{ order[2] }}$.

![Your triangle. The blue and orange arrows are the two edges that leave ${{ order[0] }}$: ${{ order[1] }} - {{ order[0] }}$ and ${{ order[2] }} - {{ order[0] }}$.](figure:your_triangle)

## Task

1. Compute the unit normal $n$ of the triangle for the vertex order ${{ order | join(', ') }}$.
2. Compute the area of the triangle.

## What to submit

- $n$: its $x$, $y$ and $z$ entries, from top to bottom. The sign counts: $-n$ is the normal of the other face.
- The area of the triangle: one number.

You may type exact forms, such as `2/3` or `sqrt(2)`.

## Example

Other points, with the vertex order $A, B, C$: $A = (1, 0, 1)$, $B = (2, 2, 1)$, $C = (1, 2, 2)$. The edges that leave $A$ are $B - A = (1, 2, 0)$ and $C - A = (0, 2, 1)$, the arrows of the first figure. (They are written as rows here, to save space.)

$$
(B - A) \times (C - A) = \begin{bmatrix} 2 \cdot 1 - 0 \cdot 2 \\ 0 \cdot 0 - 1 \cdot 1 \\ 1 \cdot 2 - 2 \cdot 0 \end{bmatrix} = \begin{bmatrix} 2 \\ -1 \\ 2 \end{bmatrix}
$$

Check: $(2, -1, 2) \cdot (1, 2, 0) = 0$ and $(2, -1, 2) \cdot (0, 2, 1) = 0$. The length is $\sqrt{4 + 1 + 4} = 3$, so $n = \left(\tfrac{2}{3}, -\tfrac{1}{3}, \tfrac{2}{3}\right)$, and the area is half of 3: $\tfrac{3}{2}$.
