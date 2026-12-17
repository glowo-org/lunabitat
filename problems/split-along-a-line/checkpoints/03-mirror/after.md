## Keep one piece, flip the other

![Your $v$ and its mirror image $m$ (teal). The shadow $p$ stays where it is; the rest $r$ flips to $-r$ (dashed).{% if dim == 3 %} This is the flat plane that holds $v$ and $d$.{% endif %}{% if short_mirror %} $p$ is short here: $v$ is nearly at a right angle to $d$.{% endif %}](figure:mirrored)

Look at the two pieces of $v$. The mirror leaves the shadow $p$ alone, because $p$ lies on the line. It flips the rest $r$ to $-r$, on the other side of the line:

$$
m = p - r = 2p - v = 2\,\frac{v \cdot d}{d \cdot d}\, d - v = {{ mirror | tex }}
$$

$p$ and $r$ are at a right angle, so $\lVert m \rVert^2 = \lVert p \rVert^2 + \lVert r \rVert^2 = \lVert v \rVert^2$. A mirror changes no length: your $m$ is as long as your $v$.

## The point

The point works the same way, once the line is moved to the origin. The foot ${{ foot_name }}$ of the perpendicular from ${{ X_name }}$ plays the part of $p$. The image lies as far beyond the foot as ${{ X_name }}$ lies before it:

$$
{{ X_name }}' = {{ foot_name }} - ({{ X_name }} - {{ foot_name }}) = 2{{ foot_name }} - {{ X_name }}, \qquad {{ foot_name }} = A + k\,e, \qquad k = \frac{({{ X_name }} - A) \cdot e}{e \cdot e}
$$

Here $e = B - A = {{ e | tex }}$ and $k = {{ k_tex }}$, so ${{ foot_name }} = ({{ foot_X | join(', ') }})$ and ${{ X_name }}' = ({{ image_X | join(', ') }})$.{% if mode == "forward" %} You met this foot already, on the way to the distance.{% else %} For the $Q$ of checkpoint 2 the foot $F$ was given, and its image is $2F - Q$, with no projection at all.{% endif %}

![The line through $A$ and $B$, ${{ X_name }}$, its foot ${{ foot_name }}$ and its image ${{ X_name }}'$ (teal).{% if dim == 2 %} In red, the slip: the image across the parallel line through the origin (gray dashed).{% else %} This is the flat plane that holds the line and ${{ X_name }}$.{% endif %}{% if close_X %} ${{ X_name }}$ is very near the line, so the right part shows it close up.{% endif %}](figure:point_mirrored)

Do not forget to move by $A$ first. If you mirror ${{ X_name }}$ across the direction $e$ alone, you get the image across the parallel line through the origin: another point.

## Where vision uses the split

- **Residuals.** The length of the rest is the distance from a point to a line: the inlier test of RANSAC, and the error whose squares a total-least-squares line fit adds up and makes as small as it can. For a plane, the distance is the shadow on the unit normal, $\lvert n \cdot (Q - A) \rvert$.
- **Shading.** The length of the shadow on the normal, with its sign, is the $n \cdot l$ of Lambert's law, from the page after checkpoint 1.
- **Highlights.** A shiny surface sends the light on in the mirror direction about its normal. Take $d = n$ of length 1 and $v = l$: your formula for $m$ becomes $2\,(n \cdot l)\,n - l$, the reflection direction of the Phong model. The highlight is brightest when the eye looks back along it.

![A highlight, with numbers of its own: the light comes from the direction $l$, and the surface has the unit normal $n$. The shadow of $l$ on $n$ (purple) stays; the rest flips, and $m = 2\,(n \cdot l)\,n - l$ is where the light goes on.](figure:phong)

The split also carries much of the linear algebra ahead. Gram–Schmidt makes vectors orthogonal by taking shadows away, one direction after another. Least squares projects onto a whole subspace at once, and its rest is orthogonal to every direction of that subspace: $r \cdot d = 0$ again, once for each column.
