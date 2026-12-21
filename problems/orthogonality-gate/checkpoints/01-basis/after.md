## What the result shows

{% if given == "corners" -%}
The two edges are the ways from $p_0$ to the other two corners:

$$
e_1 = p_1 - p_0 = {{ e1 | tex }} \qquad e_2 = p_2 - p_0 = {{ e2 | tex }}
$$

The corner $p_0$ is the origin of the marker. The pictures call it $o$.

{% endif -%}
The two edges do not lie on one line. So they are a **basis** of the image: starting at $o$, exactly one walk along the two edges leads to each pixel.

![The grid that your two edges draw across the image, with the marker shaded. The walk leads from $o$ to $q$: first along $e_1$, then along $e_2$. A short arrow is a part of an edge. The green ring is the cross. The grid and the walk may leave the image.](figure:on_the_marker)

**The drop of ink.** The way from the corner to it is $q - o = ({{ k1.d | join(", ") }})$. Its coordinates are the two numbers with $c_1\,e_1 + c_2\,e_2 = q - o$. The $x$ entries give one equation, and the $y$ entries give another:

$$
{{ k1.eq_x }} \qquad {{ k1.eq_y }}
$$

$$
c = {{ k1.c | tex }}
$$

**The cross.** This is the easy direction, a walk forward from the corner:

$$
{{ o | tex }} {{ k1.walk }} = {{ k1.pixel | tex }}
$$

## Not a dot product

The dot products of $q - o$ with the two edges are ${{ k1.dots[0] }}$ and ${{ k1.dots[1] }}$. Divide each by the squared length of its edge, and you get $\left({{ k1.s | join(", ") }}\right)$. That is not $c$ either.

This shortcut works only when the two basis vectors stand at a right angle. Yours do not: $e_1 \cdot e_2 = {{ k1.e12 }}$. The marker is a square on its sheet, but a camera that looks at it from the side sees a slanted parallelogram. In the image, a system of two equations is the only way to the coordinates.

If this checkpoint was harder than it should be, the practice problem for it is *A Grid of Your Own*.

## Next

The same two edges, now as the basis in which a map is given.
