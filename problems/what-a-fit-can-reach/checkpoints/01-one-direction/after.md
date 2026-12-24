## A column times a row

Write the projection of $b$ onto $a$ with the number at the end, and move the brackets:

$$
a\,\frac{a \cdot b}{a \cdot a} = \frac{a\,(a^\top b)}{a^\top a} = \frac{(a\,a^\top)\,b}{a^\top a}
$$

Everything except $b$ is made of $a$ alone. That is the matrix:

$$
P = \frac{a\,a^\top}{a^\top a}
$$

Below the line, a row times a column is one number, $a^\top a = {{ k1.aa }}$. Above it, a column times a row is a whole matrix, with $a_i\,a_j$ in row $i$ and column $j$. So $P$ is symmetric:

$$
P = \frac{1}{ {{ k1.aa }} }{{ k1.outer | tex }}{% if k1.reduces %} = {{ k1.P | tex }}{% endif %}
$$

Your patch splits into

$$
P\,b = {{ k1.along_name }} = {{ k1.along | tex }} \qquad b - P\,b = {{ k1.left | tex }}
$$

![Your patch as an arrow in space, with one axis for each pixel. $P\,b$ (green) is its shadow on the line of the pattern, and the leftover (purple) meets that line at a right angle.](figure:one_space)

The leftover is orthogonal to $a$, so nothing of the pattern is left in it: $a \cdot (b - P\,b) = {{ k1.check }} = 0$.

## The pattern itself must come back

A patch that already lies on the line is its own shadow. So $P\,a = a$, and to project twice is the same as to project once: $P\,P = P$.

This also tests the division. The slip is to leave it out, or to divide by the length of $a$ only. Without it, $(a\,a^\top)\,a = a\,(a^\top a) = {{ k1.aa }}\,a$: the pattern comes back ${{ k1.aa }}$ times too long. So it takes all of $a^\top a$, the squared length.

## Next

One pattern spans a line, and two span a plane. What takes the place of the division then?
