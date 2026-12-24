## One product, two answers

For the order ${{ order | join(', ') }}$ you crossed the two edges that leave ${{ order[0] }}$:

$$
({{ order[1] }} - {{ order[0] }}) \times ({{ order[2] }} - {{ order[0] }}) = {{ e1 | tex }} \times {{ e2 | tex }} = {{ cross | tex }}
$$

Its **direction** is the normal: divide the vector by its length, ${{ norm_tex }}$, and you have $n$. Its **length** is the area of the parallelogram of the two edges. The triangle is half of it, ${{ area_tex }}$, and that half is easy to forget.

![The parallelogram of the two edges (dashed), your triangle as one half of it, and the normal $n$ (drawn longer than 1). You look from the side that $n$ points to.](figure:normal_and_area)

## The order chooses the side

Start at another vertex but go round the same way (${{ same_orders[0] }}$ or ${{ same_orders[1] }}$), and you get the same $n$. Go round the other way (${{ flipped_order }}$), and you get $-n$: the same triangle, with the same area, seen from behind. From the side that $n$ points to, the vertices go round counter-clockwise.

A renderer uses this. The triangles of a closed surface are ordered so that every normal points outwards, and the renderer skips each one whose normal points away from the camera: it is on the far side of the object.

## Next

An image is flat: it has two axes, and the cross product needs three. Give every vector a third entry, 0, and it still works. Then it tells you on which side of a line a pixel lies.
