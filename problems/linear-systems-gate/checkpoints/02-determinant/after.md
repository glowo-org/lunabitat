## What the result shows

The shift $t$ moves a shape without changing its area, so only $A$ counts. $A$ multiplies every signed area by its determinant:

$$
\det A = {{ show.det_work }} = {{ show.det }}
$$

![Left: your box. Right: the parallelogram that the warp makes of it, the corners in the same order. Blue means a positive signed area, red a negative one.](figure:box_and_image)

The box is ${{ show.w }}$ wide and ${{ show.h }}$ high. In the order of the list, its corners turn {{ "the same way as" if show.positive else "the other way from" }} $(0, 0)$, $(1, 0)$, $(0, 1)$, so its signed area is ${{ show.box_area }}$. The parallelogram has

$$
{{ show.det }} \cdot {{ "(" ~ show.box_area ~ ")" if show.box_area < 0 else show.box_area }} = {{ show.area }}
$$

{% if show.det < 0 -%}
The determinant is negative: this warp **mirrors**. Corners that turn one way in the source turn the other way in the output. That is why the sign went from {{ "plus to minus" if show.positive else "minus to plus" }}.
{%- else -%}
The determinant is positive: this warp does **not mirror**, and the corners of the parallelogram turn the way the corners of the box did. The minus sign of your area comes from the order of the list alone. A warp with a negative determinant would have turned it into a plus.
{%- endif %}

![Scaling by ${{ zoom_tex }}$: the unit square (dashed) becomes a square with sides ${{ zoom_tex }}$ long (purple). Count the small cells in each.](figure:zoom_square)

Now the scaling. It makes both sides of every small square ${{ zoom_tex }}$ times as long, so it multiplies every area by ${{ show.zoom_sq }} = {{ show.zoom2 }}$, not by ${{ zoom_tex }}$. Its matrix is ${{ zoom_tex }}$ times the identity, with the determinant ${{ show.zoom2 }}$. The determinant of two steps is the product of their determinants:

$$
{{ show.zoom2 }} \cdot {{ "(" ~ show.det ~ ")" if show.det < 0 else show.det }} = {{ show.factor }}
$$

A scaling by a positive factor never mirrors, so the sign stays that of $\det A$.

If this checkpoint was harder than it should be, the practice problem for it is *Undoing a Warp*.

## Next

The same warp, run backwards.
