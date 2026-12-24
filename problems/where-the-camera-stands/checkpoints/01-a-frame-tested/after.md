## The transpose leads back

Read $Q^\top Q = I$ as two maps, one after the other: first $Q$, then $Q^\top$, and every vector is back where it started. So $Q^\top$ undoes $Q$. For a square matrix that means

$$
Q^{-1} = Q^\top
$$

In general an inverse costs a determinant and a division, or a whole elimination. For an orthogonal matrix it costs nothing: you write the columns as rows. Your rotation, for example:

$$
R = {{ k1.R | tex }} \qquad R^{-1} = R^\top = {{ k1.Rt | tex }}
$$

An orthogonal matrix also keeps every length. Move $Q$ to the other side of the dot product, as in *Points as Rows*:

$$
(Qx) \cdot (Qx) = x \cdot (Q^\top Q\,x) = x \cdot x
$$

## Only when the test is passed

Your $M$ does not pass it:

$$
M^\top M = {{ k1.G | tex }}
$$

So $M^\top$ does not quite undo $M$. The entries also say how far $M$ has drifted. On the diagonal are the squared lengths of the two columns, which should be 1. Off the diagonal is $m_1 \cdot m_2$, which should be 0: the angle between the columns is about ${{ k1.angle }}^\circ$, not $90^\circ$.

![Your two columns, with the length of each and the angle between them.](figure:drift_read)

*Six Numbers, One Rotation* repairs a matrix like this one.

## The four missing entries

The right angle gives the entry of $r_2$. Write it as $\tfrac{n}{ {{ frame.den }} }$, and look at the numerators:

$$
{{ k1.hole_eq }} \qquad \text{so} \qquad n = {{ k1.hole_n }}
$$

The length of $r_2$ would have given you the size of $n$, but not its sign. The third column is the cross product:

$$
r_3 = r_1 \times r_2 = \tfrac{1}{ {{ k1.den2 }} } {{ k1.raw | tex }} = {{ k1.r3 | tex }}
$$

![Your three columns: each has length 1 and stands at a right angle to the other two. The dashed arrow is the other candidate, $-r_3$.](figure:your_frame)

With $-r_3$ the matrix passes the test as well, but it is a mirror image. So the test says "rotation or mirror image", and the order of the cross product tells the two apart.

## Next

In vision a rotation is usually one half of a **pose**, which says how a camera stands in the world. The next checkpoint takes a pose and asks where the camera is.
