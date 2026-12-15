## The shape tells you what goes in and what comes out

$$
P = {{ P | tex }}
$$

$P$ has **three columns**, one for each coordinate that goes in. Call them $p_1$, $p_2$ and $p_3$: each one is the place where one basis vector of space is drawn. $P$ has **two rows**, one for each coordinate that comes out: the first row is what the $x$ on the paper listens to, and the second row is what the $y$ listens to. Every matrix works like this: a matrix with $m$ rows and $n$ columns takes vectors with $n$ entries and gives vectors with $m$ entries.

If you write the three landing points as rows instead, you get

$$
{{ P_rows | tex }}
$$

a matrix with three rows and two columns. It takes two numbers and gives three: a map from the paper into space, the opposite of what you want. In checkpoint 2 the same mistake gave a matrix that looked just as good as the correct one. Here the shape shows the mistake. So ask this about every matrix you meet: how many numbers go in, and how many come out?

## The box on the paper

Your corner is ${{ corner_on_basis }}$. The drawing keeps the walk and replaces the arrows, as every matrix does:

$$
{{ corner_on_basis | replace("e_", "p_") }} = {{ corner_on_columns }} = {{ drawn | tex }}
$$

![Left: the walk to the far corner in space, along three edges of the box. Right: the same walk on the paper, along the three columns of $P$, and the whole box as your drawing shows it.](figure:box_drawn)

You find the other corners in the same way, so the three columns are enough to draw the whole box. The picture of the box in space, on the left, was made in the same way: it is also a drawing on a flat page, with its own matrix.

## What a drawing loses

Three numbers went in and only two came out. Any two of your three arrows can already reach every point of the paper, just as the two arrows of *Mixing Two Colours* reached every point of the plane. So the third arrow adds no new place: it is a combination of the other two.

This has a price. Start at your corner $({{ corner | join(", ") }})$ and take one step of $({{ lost | join(", ") }})$ in space. You arrive at $({{ lost_end | join(", ") }})$, and your drawing puts this point on $({{ drawn | join(", ") }})$ too: compute it and see. The same is true for every point of the line through your corner in that direction.

![Left: the dashed line through your corner. Right: your drawing puts every point of that line on one point of the paper.](figure:same_point)

So many points of space are drawn on the same point of the paper, and the drawing does not show which one was meant. You cannot undo a drawing. A photograph loses the same thing: from one picture alone, you cannot tell how far away an object is.

<!-- page -->

## Where vision reads matrices this way

**Cameras.** Your drawing is a *parallel projection*. A camera that looks at a small object from far away, through a long lens, draws it almost exactly like this. Vision then describes the whole camera with a matrix with two rows and three columns (the *affine camera*), plus a shift of the picture. Its columns show where one step along each axis of the scene appears in the image. A camera that is close to the scene makes far things smaller. For that you must divide by the depth, and a matrix times a vector cannot divide. *Pinhole Camera Projection* shows how it is done.

**Colour.** Every photo from a phone or a camera has gone through a matrix like the one of checkpoint 3, once for every pixel. Its columns are what the three raw colours of the sensor become. Its rows are what each channel of the screen listens to.

**Grey.** *RGB to Grayscale* turns a colour into one number with the weights $0.299$, $0.587$ and $0.114$. This is a matrix with only one row:

$$
\begin{bmatrix} 0.299 & 0.587 & 0.114 \end{bmatrix}
$$

Three numbers go in and one comes out. Its row is what the grey value listens to. Green counts most, because the eye is most sensitive to green. Its three columns have one entry each: they say how bright pure red, pure green and pure blue come out. The weights sum to 1, so a pixel that is already grey keeps its value, as in checkpoint 3.

**Layers of a network.** A fully connected layer multiplies its input by a matrix of learnt weights. Each output is one row of weights dotted with the input. The row is a pattern, and the dot product measures how well the input matches it, as it did for descriptors.

For every matrix, the two questions are the same. Its columns are where the basis vectors go, and its rows are what each output listens to.
