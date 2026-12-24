## An address on the marker

{% if given == "corners" -%}
The corner $p_0$ is the marker's origin, called $o$ from here on. The two edges lead from it to the other two corners:

$$
e_1 = p_1 - p_0 = {{ e1 | tex }} \qquad e_2 = p_2 - p_0 = {{ e2 | tex }}
$$

{% endif -%}
![The grid that your two edges draw across the image, with the marker shaded. The walk leads from $o$ to $q$: first along $e_1$, then along $e_2$. The green ring is the point $\left({{ k1.at | join(", ") }}\right)$.](figure:on_the_marker)

The two edges do not lie on one line, so they are a **basis** of the image: exactly one walk along them leads from $o$ to each pixel. For $q$, that walk has to cover $q - o = ({{ k1.d | join(", ") }})$:

$$
c_1\,e_1 + c_2\,e_2 = {{ k1.d | tex }} \qquad c = {{ k1.c | tex }}
$$

The other way is easier. You know the walk, and it leads to the pixel:

$$
{{ o | tex }} {{ k1.walk }} = {{ k1.pixel | tex }}
$$

The slip here is to use dot products for $c$. The dot products of $q - o$ with the two edges, each divided by the squared length of its edge, are $\left({{ k1.s | join(", ") }}\right)$, and that is not $c$. They would be right for two edges at a right angle. In the image yours are slanted: ${e_1 \cdot e_2} = {{ k1.e12 }}$, not 0.

If this checkpoint was harder than it should be, the practice problem for it is *A Grid of Your Own*.

## Next

The same two edges, now as the basis in which a map is given.
