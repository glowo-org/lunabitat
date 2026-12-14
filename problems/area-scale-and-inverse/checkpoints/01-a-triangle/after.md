## One number for the whole plane

$$
\det A = {{ warp.show.det_work }} = {{ warp.show.det }}
$$

Your warp makes every area ${{ warp.show.det | abs }}$ times as large{% if warp.show.det < 0 %}, and it turns the plane over{% else %}, and it does not turn the plane over{% endif %}.

Your triangle $P$, $Q$, $R$ has the edges $Q - P = ({{ warp.show.u | join(", ") }})$ and $R - P = ({{ warp.show.w | join(", ") }})$. Their cross product is ${{ warp.show.twice_work }} = {{ warp.show.twice }}$, so its signed area is ${{ warp.show.tri }}$: the vertices run {{ warp.show.sense }}. The image has

$$
{{ warp.show.area_work }} = {{ warp.show.area }}
$$

That was one multiplication. The long way gives the same number. The three image points are

$$
AP = ({{ warp.show.images[0] | join(", ") }}) \qquad AQ = ({{ warp.show.images[1] | join(", ") }}) \qquad AR = ({{ warp.show.images[2] | join(", ") }})
$$

with the edges $({{ warp.show.iu | join(", ") }})$ and $({{ warp.show.iw | join(", ") }})$, whose cross product is ${{ warp.show.itwice_work }} = {{ warp.show.itwice }}$. Half of it is ${{ warp.show.area }}$ again. The long way needs corners to push through the matrix. The short way does not, so it also works for a shape without corners.

## What the signs say

{% if warp.show.det < 0 and warp.show.twice > 0 -%}
Your triangle ran counter-clockwise and its image runs clockwise. The minus sign of the answer comes from the determinant: this warp shows the picture as a mirror would, whatever else it does to it.
{%- elif warp.show.det > 0 -%}
Your determinant is positive, so the warp keeps the sense in which every outline runs. Your triangle ran clockwise, which is what its negative area says, and its image still runs clockwise. The minus sign of the answer is the triangle's own.
{%- else -%}
Your triangle ran clockwise, which is what its negative area says. The determinant is negative as well: the warp turns the plane over, so the image runs counter-clockwise, and the two minus signs make a plus.
{%- endif %}

An area on its own is never negative, and it is tempting to drop the sign of a determinant for that reason. But the size and the sign answer two questions. The size says how much the picture has grown. The sign says whether it has been mirrored, and no ruler can find that out.

The sign also depends on the order of the two products. $bc - ad$, here ${{ warp.show.swapped }}$, is the cross product of the columns with the second column first. It would call every mirror a turn and every turn a mirror.

<!-- page -->

## The product of the pivots

*Three Matches, One Affine Map* ended its elimination with a remark: the product of the pivots is a number that a later problem gives a meaning to. Here is the meaning, on your matrix first.

Eliminate $A$ as that problem did. The multiplier is $\ell_{21} = {{ warp.show.l21_work }} = {{ warp.show.l21 }}$, and row 2 minus $\ell_{21}$ times row 1 leaves

$$
U = {{ warp.show.U | tex }}
$$

The pivots are ${{ warp.A[0][0] }}$ and ${{ warp.show.u22 }}$. Their product is ${{ warp.show.pivot_product }} = {{ warp.show.det }}$, the determinant of $A$.

This is no accident of your numbers. With the letters, the second pivot is $d - \tfrac{c}{a}\,b$, and $a$ times that is $ad - bc$. There is a picture behind it too. Look at the parallelogram on the two **rows** of a matrix. Its signed area is $(a, b) \times (c, d) = ad - bc$, the same number as for the columns. Subtracting a multiple of row 1 from row 2 slides one side of that parallelogram along the direction of the other. That is a shear: the base stays, the height stays, the area stays. So elimination without row exchanges never changes the determinant, and it ends with a matrix whose determinant can be read off: the parallelogram on $(u_{11}, u_{12})$ and $(0, u_{22})$ has the area $u_{11}\,u_{22}$.

$$
\det A = \text{the product of the pivots}
$$

A pivot of zero at the end means a determinant of zero: the matrix presses every area flat. In *Three Matches, One Affine Map* the last pivot would come out as zero if the three points were on a line. That matrix had three rows, and checkpoint 4 comes back to it.

## Next

So far there was one map. A pipeline chains several, and multiplying its matrices out is the slow way to learn what it does to an area.
