## One vector for each free variable

Set one free variable to 1 and the others to 0, and let the rows of the reduced form give the rest. Do this once for each free variable: the vectors you get are a basis of the null space. Every other solution is a combination of them, with its own values of the free variables as the weights. Yours may be multiples or combinations of the ones below.

**The three lines.** Write $p = (x, y, w)$. The rows of $R$ say

$$
{{ show.R_rows[0] }} = 0 \qquad {{ show.R_rows[1] }} = 0
$$

There is one free variable, ${{ show.free_R }}$. Set it to 1:

$$
p = {{ show.point | tex }}
$$

{% if mode == "meet" -%}
This is the pixel ${{ show.pixel }}$. On the road the markings are parallel, but in the image they run together in this one pixel: the **vanishing point** of the lane.

![Your three lines again, now with numbers, and the pixel where they meet.](figure:vanishing_point)
{%- else -%}
It ends in 0, so it is no pixel: this frame shows the road from straight above, and its markings never meet. What they share is their direction, the first two entries of $p$: the **point at infinity** of *Normals, Areas and Lines Through Points*.

![Your three lines again, now with numbers. They are parallel, and the green arrow $d$ shows the direction they share: the first two entries of $p$.](figure:vanishing_point)
{%- endif %}

**One line.** One pivot leaves two free variables, ${{ show.first_free[0] }}$ and ${{ show.first_free[1] }}$, so two vectors:

$$
{{ show.line[0] | tex }} \qquad {{ show.line[1] | tex }}
$$

The first ends in 0: it is the direction in which $l_1$ runs. The second is a pixel of $l_1$, ${{ show.line_pixel }}$. Their combinations are all the points of the line. One vector alone would give a single point.

**The three points.**

$$
M \quad \longrightarrow \quad {{ show.RM | tex }}
$$

{% if space == "plane" -%}
There is one free variable, {{ show.M_free }}, so one vector: ${({{ show.planes[0] | join(', ') }})}$. {% if show.planes != show.planes_whole %}A multiple of it, in whole numbers, is{% else %}It is{% endif %} the plane ${ {{ show.plane_eqs[0] }} }$. Three points that are not on one line lie on exactly one plane.

![Your three points in space, and the one plane through them (green). The dashed lines drop each point to the floor $Z = 0$.](figure:planes_through_points)
{%- else -%}
There are two free variables, {{ show.M_free }}, so two vectors: ${({{ show.planes[0] | join(', ') }})}$ and ${({{ show.planes[1] | join(', ') }})}$. {% if show.planes != show.planes_whole %}Multiples of them, in whole numbers, are{% else %}They are{% endif %} the planes ${ {{ show.plane_eqs[0] }} }$ and ${ {{ show.plane_eqs[1] }} }$. Your three points lie on one line of space, so a plane can turn about that line and still pass through all three. Code that fits a plane to three measured points has to notice this, and pick other points.

![Your three points in space lie on one line (dashed). Every plane through that line passes through all three points; three of them are drawn, like the pages of a book about its spine.](figure:planes_through_points)
{%- endif %}

## Columns minus rank

Each pivot ties one unknown to the others, and each unknown without a pivot is free:

$$
\text{dimension of the null space} = \text{number of columns} - \text{rank}
$$

For your three matrices, that is $3 - 2 = 1$, $3 - 1 = 2$ and $4 - {{ show.M_rank }} = {{ show.M_free_count }}$.

The common slip is a sign. To solve ${{ show.R_rows[0] }} = 0$ for $x$, you take the other term to the other side, and there it changes sign. The column of $R$ copied as it is gives ${({{ show.point_copied | join(', ') }})}$, which is not on $l_1$.

## Next

All of this had zeros on the right-hand side. The next checkpoint puts numbers there.
