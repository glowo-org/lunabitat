## What the result shows

Put the two edges into the columns of a matrix $E$. It turns marker coordinates into pixel offsets, and its inverse leads back:

$$
E = {{ k2.E | tex }} \qquad E^{-1} = {{ k2.Einv | tex }}
$$

On the marker, the map has the matrix $D$. Its columns are the two points that the brief names:

$$
D = {{ map.D | tex }}
$$

An offset in pixels is not in marker coordinates, so $D$ cannot act on it directly. The map takes three steps: $E^{-1}$ turns the offset into marker coordinates, $D$ acts there, and $E$ turns the result back into pixels.

$$
M = E\,D\,E^{-1} = {{ k2.ED | tex }} {{ k2.Einv | tex }} = {{ k2.M | tex }}
$$

The first matrix of the product is $ED$.

![The marker before the map (dashed, gray) and after it (purple). The flag is a part of the picture that the app draws; it shows which way the picture lies. Blue and orange: where the two edges land, $M e_1$ and $M e_2$.](figure:map_in_image)

Check $M$ on the edges. $M e_1 = ({{ k2.Me1 | join(", ") }})$, and that is ${{ k2.lands[0] }}$. $M e_2 = ({{ k2.Me2 | join(", ") }})$, and that is ${{ k2.lands[1] }}$.

{% if map.kind == "turn" -%}
On the marker this is a quarter turn. In the image it is not: $M$ is not a rotation matrix. It carries one edge onto the line of the other, and in the image the two edges do not stand at a right angle.
{%- elif map.kind == "mirror" -%}
On the marker, the edge that is flipped stands at a right angle to the mirror line. In the image it does not, so $M$ is a slanted mirror: it flips along ${{ "e_2" if map.D[0][0] == 1 else "e_1" }}$, not straight across the line.
{%- elif map.kind == "swap" -%}
The outline of the marker lands on itself. The flag and the two colours show what happened: the edges changed places. Still, $M$ is not $D$: the four numbers of a map depend on the basis in which you write it.
{%- else -%}
In marker coordinates the map is diagonal: each edge is only multiplied by a number. $M$ is not diagonal, and it does the same thing: the four numbers of a map depend on the basis in which you write it.
{%- endif %}

With $E$ and $E^{-1}$ in each other's places you get another matrix:

$$
E^{-1} D\,E = {{ k2.other | tex }}
$$

It fails the check: it sends $e_1$ to $\left({{ k2.other_e1 | join(", ") }}\right)$, and that is not ${{ k2.lands[0] }}$.

## The vector $w$

In pixels, $w = E\,{{ w | tex }} = {{ k2.pix | tex }}$. Its coordinates $c'$ on the second marker are the numbers with $F c' = w$, where $F$ has the columns $f_1$ and $f_2$:

$$
c' = F^{-1} E\,{{ w | tex }} = {{ k2.Finv | tex }} {{ k2.pix | tex }} = {{ k2.c2 | tex }}
$$

![The same arrow $w$ on two grids. Left: the grid of $e_1$ and $e_2$, and the walk ${{ k2.w_recipe }}$. Right: the grid of $f_1$ and $f_2$, and the walk ${{ k2.c2_recipe }}$.{% if k2.parts %} A short arrow is a part of an edge.{% endif %}](figure:same_vector)

The arrow is the same in both pictures. Only the grid under it changes, and its coordinates change with the grid. The pixels are the step between the two markers: $E$ leads from your marker to the image, and $F^{-1}$ leads from the image to the second marker.

If this checkpoint was harder than it should be, the practice problem for it is *Same Map, Other Axes*.

## Next

So far the marker was flat, a shape in the image. Next it gets a place in space.
