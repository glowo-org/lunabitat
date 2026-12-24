## Convert, act, convert back

The map is known in marker coordinates, as a matrix $D$: its columns are the points where $(1, 0)$ and $(0, 1)$ go. The offsets are in pixels. Between the two stands the matrix $E$ with your two edges as its columns. $E$ turns marker coordinates into pixels, and $E^{-1}$ turns pixels into marker coordinates:

$$
D = {{ map.D | tex }} \qquad E = {{ k2.E | tex }} \qquad E^{-1} = {{ k2.Einv | tex }}
$$

So an offset takes three steps, from right to left: $E^{-1}$ converts it, $D$ acts on it, and $E$ converts the result back.

$$
M = E\,D\,E^{-1} = {{ k2.M | tex }}
$$

![The marker before the map (dashed, gray) and after it (purple), with a flag that shows which way the picture lies.](figure:map_in_image)

The vector $w$ is converted twice too, and nothing acts on it on the way. $E$ leads from your marker to pixels. With $f_1$ and $f_2$ as the columns of $F$, $F^{-1}$ leads from pixels to the second marker:

$$
c' = F^{-1} E\,{{ w | tex }} = {{ k2.Finv | tex }} {{ k2.pix | tex }} = {{ k2.c2 | tex }}
$$

The slip here is to put $E$ and $E^{-1}$ in each other's places in $M$. One edge is enough to notice it: the map sends $e_1$ to ${{ k2.lands }}$. Your $M$ does that, since $M e_1 = ({{ k2.Me1 | join(", ") }})$. But $E^{-1} D\,E$ sends $e_1$ to $\left({{ k2.other_e1 | join(", ") }}\right)$.

If this checkpoint was harder than it should be, the practice problem for it is *Same Map, Other Axes*.

## Next

So far the marker was flat, a shape in the image. Next it gets a place in space.
