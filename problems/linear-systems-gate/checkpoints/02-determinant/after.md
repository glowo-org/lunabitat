## One number for every area

The shift, the last column of $G$, moves a shape without changing its area. The first two columns, the matrix $A$, multiply every signed area by the same number, the determinant:

$$
\det A = {{ show.det_work }} = {{ show.det }}
$$

![Left: your box. Right: the parallelogram that the warp makes of it, the corners in the same order. Blue means a positive signed area, red a negative one.](figure:box_and_image)

Your box is ${{ show.w }}$ wide and ${{ show.h }}$ high, and its corners turn {{ "the same way as" if show.positive else "the other way from" }} $(0, 0)$, $(1, 0)$, $(0, 1)$. So its signed area is ${{ show.box_area }}$, and the parallelogram has

$$
{{ show.det }} \cdot {{ "(" ~ show.box_area ~ ")" if show.box_area < 0 else show.box_area }} = {{ show.area }}
$$

{% if show.det < 0 -%}
The determinant is negative: this warp **mirrors**. Corners that turn one way in the source turn the other way in the output.
{%- else -%}
The determinant is positive: this warp does **not mirror**. The minus sign of your area comes from the order of the list alone.
{%- endif %}

The scaling has a determinant too, ${{ show.zoom_sq }} = {{ show.zoom2 }}$. The determinant of two steps is the product of their determinants:

$$
{{ show.zoom2 }} \cdot {{ "(" ~ show.det ~ ")" if show.det < 0 else show.det }} = {{ show.factor }}
$$

The slip here is to count the scaling once and answer ${{ show.once }}$. It changes the width and the height of every shape, so its factor ${{ zoom_tex }}$ counts twice.

If this checkpoint was harder than it should be, the practice problem for it is *Undoing a Warp*.

## Next

The same warp, run backwards.
