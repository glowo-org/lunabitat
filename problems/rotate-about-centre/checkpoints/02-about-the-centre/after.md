## The rotation turns the first shift too

The shift by $-c$ acts first, so it stands on the right, next to the point. The shift back acts last and stands on the left. With $R$ written with three rows and three columns too:

$$
M = T(c)\,R\,T(-c) = {{ about.show.Tc | tex }} {{ about.show.R3 | tex }} {{ about.show.Tmc | tex }}
$$

Multiply the first two steps:

$$
R\,T(-c) = {{ about.show.RTmc | tex }}
$$

Look at the last column. It is $-Rc$, not $-c = ({{ about.show.minus_c | join(", ") }})$: the rotation came after the shift, so it turned the shift too. That is why the two shifts do not cancel. The third step adds $c$ to that column:

$$
M = {{ about.show.M | tex }} = \begin{bmatrix} R & c - Rc \\ 0 & 1 \end{bmatrix}
$$

On the right, $M$ is written in **blocks**: $R$ stands for its four entries, and $c - Rc$ for the two of the last column. That column is neither $c$ nor $-c$.

## The test: does the centre stay?

$M$ sends the centre to $Rc + (c - Rc) = c$, as it must when everything turns about it. Run this test on any matrix that claims to turn about a point. The same three factors the other way round, $T(-c)\,R\,T(c)$, fail it: they send $c$ to $2Rc - c = ({{ about.show.centre_goes | join(", ") }})$.

![Left: your $M$ (dashed: before). Right: the factors the other way round, a turn about $-c$ that carries the image away (red).](figure:two_products)

With scale 1, `cv2.getRotationMatrix2D` in OpenCV returns the first two rows of this matrix. The long formulas of its last column are $c - Rc$, written out.

## Next

A rotation block and a column: matrices of this shape are how vision writes down where a camera is. Cameras live in space, and there are often several of them in a row.
