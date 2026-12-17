## What the three products said

{% if mode == "join_first" -%}
**Join.** $p \times q = {{ line_raw | tex }}$ is the line ${{ eq_line }}$ through $P$ and $Q$.{% if line_small %} Its entries share a factor, and ${{ line_small | tex }}$ is the same line.{% endif %}

**Meet.** With $l$ exactly as that product gave it, $l \times m = {{ meet_raw | tex }}$. Divide by the last entry, ${{ meet_raw[2] }}$, and you get the pixel ${{ meet_tex }}$.
{%- else -%}
**Meet.** $m \times k = {{ meet_raw | tex }}$. Divide by the last entry, ${{ meet_raw[2] }}$, and you get the pixel $X = {{ meet_tex }}$.

**Join.** Take that product without dividing, and cross it with $R$ written as $({{ R | join(', ') }}, 1)$. You get ${{ line_raw | tex }}$: the line ${{ eq_line }}$ through $X$ and $R$.{% if line_small %} Its entries share a factor, and ${{ line_small | tex }}$ is the same line.{% endif %}
{%- endif %}

![Your lines again, with the line $l$ (green) and the pixel {% if mode == "join_first" %}where $l$ meets $m${% else %}$X$ where $m$ meets $k${% endif %} (green dot). The gray square is the picture.](figure:your_answer)

**Parallel.** $m \times n = {{ far_raw | tex }}${% if far_factor != 1 %}, which is ${{ far_factor }}$ times ${{ (direction + [0]) | tex }}${% endif %}.

Three remarks.

- **The order did not matter.** $b \times a$ is $-(a \times b)$, and a line times $-1$ is the same line, a point times $-1$ the same point. In checkpoints 1 and 2 the sign was the answer. Here the scale is free, and the sign is part of the scale.
- **Divide last, and only to read the pixel.** While you compute, any multiple of a homogeneous vector is as good as any other. You see the pixel once the last entry is 1. The first two entries of a vector that ends in ${{ meet_raw[2] }}$ are not the pixel.
- **A last entry of 0 is not an error.** $m$ and $n$ are parallel, so no pixel lies on both, and the product says so: there is nothing to divide by. What is left, $({{ direction | join(', ') }})$, is the direction of the two lines. A line $a x + b y + c = 0$ runs along $(b, -a)$, perpendicular to $(a, b)$; $c$ only moves it sideways. Walk along either line for ever, and this is the direction you are heading in. Such a vector is called a **point at infinity**. With these points included, two different lines always meet in exactly one point, so code that intersects lines with a cross product needs no special case for parallel ones.

![The lines $m$ and $n$ run side by side. The green arrows point along both, in the direction $({{ direction | join(', ') }})$ that $m \times n$ gives.](figure:parallel)

<!-- page -->

## Where two lines of a photograph meet

The two rails of a straight track never meet. In a photograph taken along the track, they do: their images are two lines that run together, and the pixel where those lines cross is the **vanishing point** of the track.

![A track seen along its length. Two clicked pixels on each rail give two lines (dashed), and they meet at the vanishing point $v$, on the horizon.](figure:rails)

To find it, you do exactly what you have just done. Click two pixels on each rail, $p_1, p_2$ and $p_3, p_4$. Then

$$
v = (p_1 \times p_2) \times (p_3 \times p_4)
$$

is the vanishing point: two joins and a meet, three cross products, and no special cases. If the camera looks at the track straight from the side, the rails stay parallel in the image, and $v$ comes out with a last entry of 0, as your $m \times n$ did. Nothing breaks. The vanishing point has moved to infinity, and its first two entries still give the direction of the rails in the image.

This is what a camera does to parallel lines: it takes their common direction, a point at infinity of the world, and puts it at a pixel. A lot follows from this.

- **The horizon.** All lines that lie in the ground and point the same way share a vanishing point. Another direction in the ground gives another vanishing point. The line through two of them, one more cross product, is the horizon of the ground.
- **Calibration.** The vanishing points of three directions at right angles to each other, such as the edges of a building, are enough to find the focal length of the camera that took the picture, if its pixels are square.
- **Lines as data.** The fundamental matrix of two views turns a pixel of one view into a line of the other, given as three numbers $(a, b, c)$. You now know how to read them, how to test whether a pixel lies on that line, and how to cross it with another line.

Real edges are found with noise. Three lines that should pass through one vanishing point miss each other a little, and no single cross product can pick a point. The question becomes: which $x$ makes all the $l_i \cdot x$ as small as possible together? That is a least-squares problem, for a later block.

## One operation

- $a \times b$ is **perpendicular** to $a$ and $b$: the normal of a triangle, the line through two pixels, the point on two lines.
- Its **length** is an area: twice the triangle's.
- Its **sign** is a side: which face of a triangle you see, and whether a pixel is to the left or to the right of an edge.
