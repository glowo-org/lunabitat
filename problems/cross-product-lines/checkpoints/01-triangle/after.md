## One product, two answers

For the order ${{ order | join(', ') }}$ you crossed the two edges that leave ${{ order[0] }}$:

$$
({{ order[1] }} - {{ order[0] }}) \times ({{ order[2] }} - {{ order[0] }}) = {{ e1 | tex }} \times {{ e2 | tex }} = {{ cross | tex }}
$$

Its length is ${{ norm_tex }}$. That is the area of the parallelogram of the two edges, and your triangle is half of it: ${{ area_tex }}$. Divide the same vector by its length and you have $n$. One computation gave both answers: the length gave the area, and the direction gave the normal.

![The parallelogram of the two edges (dashed), your triangle as one half of it, and the normal $n$ (drawn longer than 1), from the middle of the triangle.](figure:normal_and_area)

Three things to keep in mind.

- **The half.** The length of a cross product is the area of the parallelogram. For a triangle you must take half of it yourself. It is the easiest step of this problem to forget.
- **The order is the orientation.** Start at another vertex but go round the same way (${{ same_orders[0] }}$ or ${{ same_orders[1] }}$), and you get the same $n$. Go round the other way (${{ flipped_order }}$), and you get $-n$: the same triangle, seen from behind. The area is the same for every order; the order only decides which of the two normals you get.
- **The middle entry.** A common way to compute a cross product covers one row at a time and takes the $2 \times 2$ pattern of the other two rows. For the middle entry, that pattern gives $a_1 b_3 - a_3 b_1$: the right number with the wrong sign. The middle entry needs a minus in front. The length does not change, so the area still comes out right, but the direction is wrong. Only the dot-product check shows it.

## What a renderer does with a normal

**Back-face culling.** The triangles of a closed surface are ordered so that every normal points outwards. A camera at the point $E$ sees the outside of a triangle only when $n$ points towards the camera's side:

$$
n \cdot (E - A) > 0
$$

Any vertex of the triangle can stand in for $A$. When the number is negative, the triangle is on the far side of the object, hidden behind the near side, so the renderer skips it. One dot product per triangle removes about half of all triangles.

Try it on yours, with a camera at the origin $O$. $n$ is a positive multiple of $({{ cross | join(', ') }})$, so $n \cdot (O - A)$ has the same sign as $-({{ cross | join(', ') }}) \cdot ({{ A | join(', ') }}) = {{ facing }}$. For the vertex order ${{ order | join(', ') }}$, this camera sees the **{{ face }}** of your triangle{{ "" if face == "front" else ", and a renderer that culls would not draw it" }}.

![The camera at $O$, your triangle, its normal $n$ at $A$, and the arrow $O - A$ from $A$ to the camera (dashed). {% if face == "front" %}The two arrows point to the same side of the triangle: the camera sees its front.{% else %}The two arrows point to opposite sides of the triangle: the camera sees its back.{% endif %}{% if near_plane %} Here $O$ lies almost in the plane of the triangle, so the dashed arrow nearly runs along it, and the camera sees the triangle almost edge-on.{% endif %}](figure:camera)

**Shading.** A matte surface is as bright as $n \cdot \ell$, where $\ell$ is the unit vector towards the light. That dot product is the cosine of the angle between the two. This is why $n$ must have length 1.

**Normals from depth.** A depth camera gives a 3D point for every pixel. Cross the step to the right neighbour with the step to the neighbour below, and you have the surface normal at that pixel. Do this at every pixel, and a depth map becomes a normal map.

## Next

An image is flat: it has two axes, and the cross product needs three. Give every vector a third entry, 0, and it still works. Then it tells you on which side of a line a pixel lies.
