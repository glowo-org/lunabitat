## What $M^\top M$ says

Every entry is a column of $M$ dotted with a column of $M$:

$$
M^\top M = \begin{bmatrix} m_1 \cdot m_1 & m_1 \cdot m_2 \\ m_2 \cdot m_1 & m_2 \cdot m_2 \end{bmatrix} = {{ k1.G | tex }}
$$

with

$$
\begin{aligned} m_1 \cdot m_1 &= {{ k1.work[0] }} \\ m_1 \cdot m_2 &= {{ k1.work[1] }} \\ m_2 \cdot m_2 &= {{ k1.work[2] }} \end{aligned}
$$

For a rotation this would be the identity. Yours is not, and each entry says what went wrong.

The diagonal holds the squared lengths. {% if k1.unit[0] %}The first column still has length 1.{% else %}The first column has the length ${{ k1.len[0] }}$: it is too {{ 'long' if k1.long[0] else 'short' }}.{% endif %} {% if k1.unit[1] %}The second column still has length 1.{% else %}The second column has the length ${{ k1.len[1] }}$: it is too {{ 'long' if k1.long[1] else 'short' }}.{% endif %}

The entry off the diagonal is $m_1 \cdot m_2$, which is the product of the two lengths and the cosine of the angle between the columns. It is not zero, so the angle is not a right angle: it is about ${{ k1.angle }}^\circ$, too {{ 'narrow' if k1.narrow else 'wide' }}.

![Your two columns again, with what $M^\top M$ knows about them: the length of each, and the angle between them.](figure:drift_read)

So $M^\top M$ is more than a yes or a no. It measures the drift: how far the diagonal is from 1, and how far the other entry is from 0. A program that tracks a rotation runs this test from time to time and repairs the matrix when the numbers grow. *Six Numbers, One Rotation*, a later problem of this block, does the repair.

## Columns, not rows

The other product, $M M^\top$, dots the **rows** of $M$ with each other:

$$
M\,M^\top = {{ k1.rows | tex }}
$$

For your $M$ the two products differ. For a true rotation both are the identity, and the next section shows why.

## The transpose leads back

Read $Q^\top Q = I$ once more, as a statement about maps: first $Q$, then $Q^\top$, and every vector is back where it started. So $Q^\top$ undoes $Q$. For a square matrix that means

$$
Q^{-1} = Q^\top
$$

In *Undoing a Warp* an inverse cost a determinant and a division, and in *Same Map, Other Axes* a whole elimination. For an orthogonal matrix it costs nothing: you write the rows as columns. And since $Q^\top$ is the inverse, the other order is the identity too, $Q\,Q^\top = I$: the rows of an orthogonal matrix are orthonormal as well.

There is a second thing the test gives. *Points as Rows* had the rule $(Ax) \cdot y = x \cdot (A^\top y)$. Put $Ay$ in the place of $y$, and it reads $(Ax) \cdot (Ay) = x \cdot (A^\top A\,y)$. With $Q^\top Q = I$ it says

$$
(Qx) \cdot (Qy) = x \cdot y
$$

All dot products stay as they were. So lengths stay, and angles stay: an orthogonal matrix moves a shape without changing it. That is why rotations and mirrors pass the test, and why a drifted matrix, which stretches, does not.

<!-- page -->

## The missing entry

Write the missing entry of $r_2$ as $\tfrac{n}{ {{ frame.den }} }$. The second column must stand at a right angle to the first. All entries are over ${{ frame.den }}$, so it is enough to look at the numerators:

$$
{{ k1.hole_eq }} \qquad \text{so} \qquad n = {{ k1.hole_n }}
$$

The missing entry is ${{ k1.hole }}$. The length agrees: ${{ k1.size_eq }}$, which is ${{ frame.den }}^2$, so the column has length 1.

The length alone would have given you the size of the entry, but not its sign. With ${{ k1.other_sign }}$ the column still has length 1, but its dot product with $r_1$ is ${{ k1.other_dot }}$ and not zero.

## The third column

It is the cross product of the first two. Take the numerators again, $({{ k1.n1 | join(", ") }})$ and $({{ k1.n2 | join(", ") }})$:

$$
\begin{aligned} {{ k1.cross_work[0] }} \\ {{ k1.cross_work[1] }} \\ {{ k1.cross_work[2] }} \end{aligned}
$$

Each of the two columns carries a factor $\tfrac{1}{ {{ frame.den }} }$, so the cross product carries $\tfrac{1}{ {{ k1.den2 }} }$:

$$
r_3 = \tfrac{1}{ {{ k1.den2 }} } {{ k1.raw | tex }} = {{ k1.r3 | tex }} \qquad R = {{ k1.R | tex }}
$$

You did not have to make $r_3$ a unit vector. The cross product of two vectors has the area of their parallelogram as its length, and two unit vectors at a right angle span a square of area 1. Check it: ${{ k1.third_size }}$, which is ${{ frame.den }}^2$, so the length is 1.

![Your three columns in space: each has length 1 and stands at a right angle to the other two. The dashed arrow is the other candidate for the third column.](figure:your_frame)

The other candidate is

$$
-r_3 = {{ k1.mirror | tex }}
$$

With it the matrix still passes the test $Q^\top Q = I$, so it is orthogonal. But it is not a rotation: it is a rotation followed by a mirror, and it turns a right hand into a left hand. Its determinant is $-1$, where a rotation has $+1$. So the test alone does not say "rotation". It says "rotation or mirror image", and the order of the cross product, or the sign of the determinant, tells the two apart.

## Six numbers are enough

You filled in four of nine entries, and you could have filled in more: the first two columns of a rotation fix the third. This is why some programs store or predict only six numbers for a rotation, and build the rest.

## Next

In vision a rotation matrix is usually one half of a **pose**, which says how a camera stands in the world. The next checkpoint takes a pose and asks where the camera is.
