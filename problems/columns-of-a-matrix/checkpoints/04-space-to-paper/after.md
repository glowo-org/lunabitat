## The shape says what goes in and what comes out

$$
P = {{ P | tex }}
$$

$P$ has **three columns**, one for each coordinate that goes in: the places where the three basis vectors of space are drawn. It has **two rows**, one for each coordinate that comes out. Every matrix works like this: with $m$ rows and $n$ columns, it takes vectors with $n$ entries and gives vectors with $m$ entries.

Your corner is ${{ corner_on_basis }}$. With $p_1$, $p_2$ and $p_3$ for the columns of $P$, the drawing keeps the walk and replaces the arrows:

$$
{{ corner_on_basis | replace("e_", "p_") }} = {{ corner_on_columns }} = {{ drawn | tex }}
$$

![Left: the walk to the far corner in space, along three edges of the box. Right: the same walk on the paper, along the three columns of $P$, and the whole box as your drawing shows it.](figure:box_drawn)

If you write the three landing points as rows instead, you get

$$
{{ P_rows | tex }}
$$

This matrix takes two numbers and gives three: a map from the paper into space. In checkpoint 2 the same mistake was hard to see. Here the shape shows it.

A camera that looks at a small object from far away draws it almost like this. Vision describes such a camera with a matrix with two rows and three columns, plus a shift. The columns show where one step along each axis of the scene appears in the image.

So for any matrix, ask where the basis vectors land. The same question gives you the matrix of a turn, a mirror or a slant of the plane. Each has two rows and two columns, and there is no formula to remember: *Rotation, Scale, Shear, Mirror* finds them this way.
