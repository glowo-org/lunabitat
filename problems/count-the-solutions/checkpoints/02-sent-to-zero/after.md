## The point on three lines

Call the three entries of $p$ $x$, $y$ and $w$. The two rows of $R$ that are not zero say

$$
{{ show.R_rows[0] }} = 0 \qquad {{ show.R_rows[1] }} = 0
$$

Two pivots, so one free variable, ${{ show.free_R }}$. Set it to 1:

$$
p = {{ show.point | tex }}
$$

{% if mode == "meet" -%}
It ends in 1, so it is a pixel as it stands: ${{ show.pixel }}$. All three lane markings pass through it. On the road the markings are parallel, and the camera, looking along the road, makes them run together in this one pixel: the **vanishing point** of the lane. Any multiple of the vector, such as ${{ show.point_other | tex }}$, is the same point and a basis just as good.
{%- else -%}
It ends in 0. No pixel is on all three lines, because the lines are parallel: this frame shows the road from straight above, and its lane markings never run together. What they share is their direction, ${{ show.direction }}$, and the vector says exactly that. It is the **point at infinity** of *Normals, Areas and Lines Through Points*, which there came out of a cross product of two parallel lines.
{%- endif %}

The null space of $A$ has dimension 1: a line through the origin in the space of $(x, y, w)$, and all of it stands for a single point of the image.

*Undoing a Warp* ended on this question for a matrix of three rows, and answered it with a cross product: a vector perpendicular to two rows. That works here too. $l_1 \times l_2 = ({{ show.cross12 | join(', ') }})$ is a multiple of your $p$, and the third line passes through it because it is a combination of the first two. But a cross product needs vectors of exactly three entries, and it returns one vector. $R$ works for a matrix of any shape, and it shows when one vector is not enough.

## The points of one line

A matrix of one row needs one step: divide by the first entry that is not zero.

$$
\begin{bmatrix} {{ show.first_R | join(' & ') }} \end{bmatrix}
$$

One pivot, two free variables, ${{ show.first_free[0] }}$ and ${{ show.first_free[1] }}$, and so two special solutions:

$$
{{ show.line[0] | tex }} \qquad {{ show.line[1] | tex }}
$$

{% if swap -%}
The first ends in 0: it is the point at infinity in the direction ${{ show.line_direction }}$, along which $l_1$ runs. The second ends in 1: it is the pixel ${{ show.line_pixel }}$, where $l_1$ crosses the $y$ axis.
{%- else -%}
The first ends in 0: it is the point at infinity in the direction ${{ show.line_direction }}$, along which $l_1$ runs. The second ends in 1: it is the pixel ${{ show.line_pixel }}$, where $l_1$ crosses the $x$ axis.
{%- endif %}
 Any two different points of $l_1$ are a basis as good as these{% if mode == "meet" %}, and the vanishing point may be one of them{% endif %}.

So the null space of a line is the set of its points, and it has dimension 2. One vector cannot be a basis of it: its multiples are all the same point. This is why it takes two points to fix a line, and the cross product $p \times q$, which returns the line through two points, makes the same trip the other way.

## The planes through three points

$$
M = {{ M | tex }} \qquad \text{reduces to} \qquad {{ show.RM | tex }}
$$

The pivots stand in columns {{ show.M_pivots }}: rank {{ show.M_rank }}.

{% if space == "plane" -%}
Four unknowns and three pivots leave one free variable, {{ show.M_free }}, and one special solution:

$$
{{ show.planes[0] | tex }}{% if show.planes[0] != show.planes_whole[0] %} \qquad \text{or a multiple of it, such as} \qquad {{ show.planes_whole[0] | tex }}{% endif %}
$$

That is the plane ${{ show.plane_eqs[0] }}$. Put each of your three points into it to check. Three points that are not on one line lie on exactly one plane, and the null space, of dimension 1, is that plane with its free scale.

There is a shortcut that you know: the normal of the triangle $P_1 P_2 P_3$ is $(P_2 - P_1) \times (P_3 - P_1) = ({{ show.normal | join(', ') }})$, and the first three entries of your vector are a multiple of it.
{%- else -%}
The third row has gone to zero. Four unknowns and two pivots leave two free variables, {{ show.M_free }}, and two special solutions:

$$
{{ show.planes[0] | tex }} \qquad {{ show.planes[1] | tex }}
$$

Scaled to whole numbers, they are the planes ${{ show.plane_eqs[0] }}$ and ${{ show.plane_eqs[1] }}$. Each passes through all three points, and so does every combination of the two.

The rank fell to 2 because your three points lie on one line of space: $P_2 - P_1$ and $P_3 - P_1$ are parallel, and their cross product, the normal that a triangle would have, is $(0, 0, 0)$. The planes through a line are as many as the positions of a door on its hinges. A routine that fits a plane to three points of a depth camera has nothing to return here. It has to notice the second free variable, drop the three points and draw three others.
{%- endif %}

<!-- page -->

## Columns minus rank

- The three lines, $A$: 3 unknowns, rank 2, a null space of dimension 1.
- One line, $l_1$: 3 unknowns, rank 1, a null space of dimension 2.
- The three points, $M$: 4 unknowns, rank {{ show.M_rank }}, a null space of dimension {{ show.M_free_count }}.

Each pivot ties one unknown to the others, and each unknown without a pivot is free:

$$
\text{dimension of the null space} = \text{number of columns} - \text{rank}
$$

Every independent equation takes one dimension away, and an equation that repeats the others takes none.

## Three slips

- **The sign of the free column.** The row ${{ show.R_rows[0] }} = 0$ is solved for $x$ by taking the other term across the equals sign, where it changes sign. Copy the free column of $R$ as it stands and you get ${{ show.point_copied | tex }}$, which is not on $l_1$.
- **The transpose.** Checkpoint 1 ended on the way your lines depend on each other. With everything on one side, it reads ${{ show.left_sum }} = 0$. The three coefficients, ${{ show.left | tex }}$, are a vector sent to zero too, but by $A^\top$, whose columns are the lines. That vector says how the lines depend on each other. It is not a point on them.
- **One vector for two.** With two free variables the null space is a plane through the origin, and a single vector spans only a line in it.

## Next

All of this was about a right-hand side of zeros. The next checkpoint puts numbers there.
