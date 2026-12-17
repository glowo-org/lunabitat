## One number for the whole plane

$$
\det A = {{ warp.show.det_work }} = {{ warp.show.det }}
$$

![The unit square (dashed) and the parallelogram your $A$ makes of it, with the signed area ${{ warp.show.det }}$. {% if warp.show.det < 0 %}It is red: the turn from $a_1$ to $a_2$ is clockwise.{% else %}It is blue: the turn from $a_1$ to $a_2$ is counter-clockwise.{% endif %}](figure:your_parallelogram)

Your warp makes every area ${{ warp.show.det | abs }}$ times as large{% if warp.show.det < 0 %}, and it turns the plane over{% else %}, and it does not turn the plane over{% endif %}.

Now your triangle $P$, $Q$, $R$. Its edges are $Q - P = ({{ warp.show.u | join(", ") }})$ and $R - P = ({{ warp.show.w | join(", ") }})$. Their cross product is ${{ warp.show.twice_work }} = {{ warp.show.twice }}$, so the triangle's signed area is ${{ warp.show.tri }}$: its corners run {{ warp.show.sense }}. The image has the signed area

$$
{{ warp.show.area_work }} = {{ warp.show.area }}
$$

![Your triangle and its image. Each one is blue when its corners run counter-clockwise and red when they run clockwise.](figure:triangle_before_after)

That was one multiplication. You can check it the long way. The three image points are

$$
AP = ({{ warp.show.images[0] | join(", ") }}) \qquad AQ = ({{ warp.show.images[1] | join(", ") }}) \qquad AR = ({{ warp.show.images[2] | join(", ") }})
$$

with the edges $({{ warp.show.iu | join(", ") }})$ and $({{ warp.show.iw | join(", ") }})$. Their cross product is ${{ warp.show.itwice_work }} = {{ warp.show.itwice }}$, and half of it is ${{ warp.show.area }}$ again. The long way needs corners to push through the matrix. The short way does not, so it also works for a shape without corners.

## What the signs say

{% if warp.show.det < 0 and warp.show.twice > 0 -%}
Your triangle ran counter-clockwise, and its image runs clockwise. The minus sign of the answer comes from the determinant: this warp mirrors the picture, whatever else it does.
{%- elif warp.show.det > 0 -%}
Your determinant is positive, so the warp keeps the direction in which every outline runs. Your triangle ran clockwise, as its negative area says, and its image still runs clockwise. The minus sign of the answer belongs to the triangle.
{%- else -%}
Your triangle ran clockwise, as its negative area says. The determinant is negative too: the warp turns the plane over, so the image runs counter-clockwise. The two minus signs make a plus.
{%- endif %}

A ruler never measures a negative area, so it is tempting to drop the sign of a determinant. Don't: the size and the sign answer two different questions. The size says how much the picture has grown. The sign says whether it is mirrored, and no ruler can tell you that.

The order of the two products matters as well. $bc - ad$, here ${{ warp.show.swapped }}$, is the cross product with the second column first. It would call every map that mirrors one that does not, and the other way round.

## Try it

![Your $A$ as a map you can hold. Drag the tips of $a_1$ and $a_2$ and watch the readout. Drag $a_2$ across the line of $a_1$: the parallelogram goes flat at $\det = 0$, and on the other side the letter F is mirrored and the square turns red.](figure:drag_your_warp)

<!-- page -->

## The product of the pivots

*Three Matches, One Affine Map* ended its elimination with a remark: the product of the pivots is a number that a later problem explains. Here is the explanation, on your matrix first.

Eliminate $A$ as that problem did. The multiplier is $\ell_{21} = {{ warp.show.l21_work }} = {{ warp.show.l21 }}$. Row 2 minus $\ell_{21}$ times row 1 leaves

$$
U = {{ warp.show.U | tex }}
$$

![Left: your $A$, with its first pivot (blue) and the entry that elimination clears (orange). Right: $U$, with its two pivots (blue).](figure:pivots)

The pivots are ${{ warp.A[0][0] }}$ and ${{ warp.show.u22 }}$. Their product is ${{ warp.show.pivot_product }} = {{ warp.show.det }}$: the determinant of $A$.

This is not luck. Look at the parallelogram on the two **rows** of $A$. Its signed area is $(a, b) \times (c, d) = ad - bc$, the same number as for the columns. Elimination subtracts $\ell_{21}$ times row 1 from row 2, and that slides the tip of row 2 along the direction of row 1.

![The parallelogram on the rows $r_1$ and $r_2$ of your $A$ (dashed), and the one on $r_1$ and $r_2' = r_2 - \ell_{21} r_1$ (filled). The tip of row 2 slides along the direction of $r_1$ (purple, dashed): the base and the height stay the same.](figure:rows_shear)

That slide is a shear. The base stays, the height stays, so the area stays: elimination without row exchanges never changes the determinant. At the end, row 2 is $(0, u_{22})$, and the parallelogram on $(u_{11}, u_{12})$ and $(0, u_{22})$ has the area $u_{11}\,u_{22}$. With letters: the second pivot is $d - \tfrac{c}{a}\,b$, and $a$ times it is $ad - bc$.

$$
\det A = \text{the product of the pivots}
$$

A last pivot of zero means a determinant of zero: the matrix presses every area flat. In *Three Matches, One Affine Map* the last pivot was zero when the three points were on a line. That matrix had three rows, and a later checkpoint comes back to it.

## Next

So far there was one map. A pipeline chains several of them. Multiplying all their matrices is the slow way to find out what the pipeline does to areas.
