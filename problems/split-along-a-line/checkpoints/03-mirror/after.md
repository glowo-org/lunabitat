## Keep one piece, flip the other

![Your $v$ and its mirror image $m$ (teal). The shadow $p$ stays where it is; the rest $r$ flips to $-r$ (dashed).{% if dim == 3 %} This is the flat plane that holds $v$ and $d$.{% endif %}{% if short_mirror %} $p$ is short here: $v$ is nearly at a right angle to $d$.{% endif %}](figure:mirrored)

The mirror leaves the shadow $p$ alone, because $p$ lies on the line. It flips the rest $r$ to $-r$, on the other side of the line:

$$
m = p - r = 2p - v = {{ mirror | tex }}
$$

## The point

{% if mode == "forward" -%}
The last page found the foot $F = ({{ foot_X | join(', ') }})$ of the perpendicular from $Q$. It takes the place of $p$, and the image lies as far beyond the foot as $Q$ lies before it:

$$
Q' = 2F - Q = ({{ image_X | join(', ') }})
$$
{%- else -%}
Move everything by $-A$ first. The foot $G$ of the perpendicular from $R$ then takes the place of $p$, and the image lies as far beyond the foot as $R$ lies before it:

$$
e = B - A = {{ e | tex }}, \qquad \frac{(R - A) \cdot e}{e \cdot e} = {{ k_tex }}
$$

$$
G = A + \frac{(R - A) \cdot e}{e \cdot e}\, e = ({{ foot_X | join(', ') }})
$$

$$
R' = 2G - R = ({{ image_X | join(', ') }})
$$
{%- endif %}

![The line through $A$ and $B$, ${{ X_name }}$, its foot ${{ foot_name }}$ and its image ${{ X_name }}'$ (teal).{% if dim == 2 %} In red, the slip described below.{% else %} This is the flat plane that holds the line and ${{ X_name }}$.{% endif %}{% if close_X %} ${{ X_name }}$ is very near the line, so the right part shows it close up.{% endif %}](figure:point_mirrored)

The slip is to forget $A$. If you mirror ${{ X_name }}$ across the direction $e = B - A$ alone, you get the image across the parallel line through the origin{% if dim == 2 %} (gray dashed){% endif %}: another point.

A highlight on a shiny surface is the same mirror. Put the unit normal $n$ in place of $d$ and the direction $l$ towards the light in place of $v$: then $m = 2\,(n \cdot l)\,n - l$ is the direction in which the light leaves.

So one split gave you all three: the shadow is the part along the line, the length of the rest is the distance, and flipping the rest is the mirror.
