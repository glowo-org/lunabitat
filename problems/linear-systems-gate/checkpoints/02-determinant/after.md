## What the result shows

$$
\det A = {{ show.det_work }} = {{ show.det }}
$$

The shift $t$ moves a shape and leaves its area alone, so only $A$ counts, and $A$ multiplies every signed area by its determinant.

The box is ${{ show.w }}$ wide and ${{ show.h }}$ high, and its corners, in the order of the list, turn {{ "the same way as" if show.positive else "the other way from" }} $(0, 0)$, $(1, 0)$, $(0, 1)$: its signed area is ${{ show.box_area }}$. The parallelogram has

$$
{{ show.det }} \cdot {{ "(" ~ show.box_area ~ ")" if show.box_area < 0 else show.box_area }} = {{ show.area }}
$$

{% if show.det < 0 -%}
The determinant is negative: this warp **mirrors**. Whatever turned one way in the source turns the other way in the output, and that is why the area went from {{ "plus to minus" if show.positive else "minus to plus" }}.
{%- else -%}
The determinant is positive: this warp does **not mirror**, and the corners of the parallelogram turn the way the corners of the box did. The minus sign of your area comes from the order of the list alone. A warp with a negative determinant would have turned it into a plus.
{%- endif %}

The scaling multiplies both sides of every small square by ${{ zoom_tex }}$, so every area by ${{ show.zoom_sq }} = {{ show.zoom2 }}$, not by ${{ zoom_tex }}$: its matrix is ${{ zoom_tex }}$ times the identity, with the determinant ${{ show.zoom2 }}$. The determinant of two steps is the product of their determinants:

$$
{{ show.zoom2 }} \cdot {{ "(" ~ show.det ~ ")" if show.det < 0 else show.det }} = {{ show.factor }}
$$

A scaling by a positive factor never mirrors, so the sign is still that of $\det A$.

If this checkpoint cost you more than it should, the practice problem for it is *Undoing a Warp*.

## Next

The same warp, run backwards.
