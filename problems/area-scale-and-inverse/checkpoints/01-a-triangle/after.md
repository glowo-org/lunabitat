## One number for every shape

$$
\det A = {{ warp.show.det_work }} = {{ warp.show.det }}
$$

Your warp makes every area ${{ warp.show.det | abs }}$ times as large{% if warp.show.det < 0 %}, and it turns the plane over{% else %}, and it does not turn the plane over{% endif %}. Your triangle has the signed area ${{ warp.show.tri }}$, so its image has

$$
{{ warp.show.area_work }} = {{ warp.show.area }}
$$

![Your triangle and its image. Each one is blue when its corners run counter-clockwise and red when they run clockwise.](figure:triangle_before_after)

You did not have to push a single corner through the matrix, so this works for a shape without corners too.

Why is it the same number everywhere? Look at the slanted grid below. The matrix keeps the grid lines straight, parallel and evenly spaced, so every small square becomes a copy of the same parallelogram. And every shape is made of small squares.

![Your $A$, to drag by the tips of $a_1$ and $a_2$. Move $a_2$ across the line of $a_1$: the parallelogram goes flat at $\det = 0$, and on the other side the letter F changes to its mirror image.](figure:drag_your_warp)

## Keep the sign

{% if warp.show.det < 0 and warp.show.twice > 0 -%}
Your triangle ran counter-clockwise, and its image runs clockwise. The minus sign of the answer comes from the determinant: this warp mirrors the picture.
{%- elif warp.show.det > 0 -%}
Your determinant is positive, so every outline keeps its direction. The minus sign of the answer belongs to the triangle: it ran clockwise, and its image still does.
{%- else -%}
Your triangle ran clockwise. The determinant is negative too: the warp mirrors the picture, so the image runs counter-clockwise. The two minus signs make a plus.
{%- endif %}

A ruler never measures a negative area, so it is tempting to drop the sign. But only the sign tells you about the mirror. Code that fits a rotation to matched points checks it: a "rotation" with the determinant $-1$ is a mirror, and no real movement of a rigid object makes one.

## Next

So far there was one map. A pipeline chains several of them, and multiplying all their matrices is the slow way to find out what it does to areas.
