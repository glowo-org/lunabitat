---
title: One entry still open
kind: answer
fields: [det, k, v]
label_det: "The determinant of $H = {{ open.H | tex }}$ for $k = {{ open.k0 }}$"
label_k: "The value of $k$ for which $H$ is singular"
label_v: "With that value of $k$ in $H$: a vector $v$, not the zero vector, with $Hv = 0$, its three entries from top to bottom. Any nonzero multiple passes"
up_to_v: scale
---
## Three rows, three columns

A matrix with three rows and three columns maps space to space. In the plane the determinant scales areas; in space it scales volumes. The matrix sends the unit cube, with the edges $e_1$, $e_2$ and $e_3$, to a slanted box with the three columns as its edges. The **determinant** is the volume of that box, with a sign, and the matrix multiplies every volume by it.

## The volume of a slanted box

Look at a box with the edges $a$, $b$ and $c$: three vectors that leave one corner.

![The box on $a$, $b$ and $c$. Its base is the parallelogram on $b$ and $c$ (gray). The cross product $b \times c$ (purple) stands perpendicular to the base. The height is how far $a$ reaches above the base (dashed).](figure:slanted_box)

Its volume is the area of the base times the height. *Normals, Areas and Lines Through Points* found one vector that holds both things you need, the cross product

$$
b \times c = \begin{bmatrix} b_2 c_3 - b_3 c_2 \\ b_3 c_1 - b_1 c_3 \\ b_1 c_2 - b_2 c_1 \end{bmatrix}
$$

It is perpendicular to the base, and its length is the area of the base. The height is how far $a$ reaches in that perpendicular direction. A dot product multiplies exactly these two: the length of one vector and the reach of the other along it.

$$
\text{volume, with a sign} = a \cdot (b \times c)
$$

This number is the **triple product** of $a$, $b$ and $c$. It is positive when $a$ lies on the side of the base that $b \times c$ points to, and negative on the other side.

Two facts about it, without proof:

- Any face of the box can be the base: $a \cdot (b \times c) = b \cdot (c \times a) = c \cdot (a \times b)$. Swapping two of the three vectors changes the sign and nothing else.
- The three **rows** of a matrix give the same number as its three columns. In the plane you can see this: $ad - bc$ stays the same when $b$ and $c$ swap places.

So, with $r_1$, $r_2$ and $r_3$ for the rows of a matrix $H$:

$$
\det H = r_1 \cdot (r_2 \times r_3)
$$

## Singular

![The same $b$ and $c$, but now $a$ lies in their plane. The box is flat: it has a base and no height, and its volume is 0.](figure:flat_box)

When the determinant is 0, the box is flat. The matrix presses the whole of space into a plane, or into something even smaller, and every volume becomes 0. Nothing can undo that, because many points have landed on the same place. Such a matrix has no inverse, and it is called **singular**.

## Your matrix

Two photos of a flat scene, such as a poster or a facade, are related by a matrix with three rows and three columns that acts on pixels written as $(x, y, 1)$. *Homography from Point Matches* estimates one from matched points. Suppose an estimator has settled eight of the nine entries, but one entry, $k$, still changes from one iteration to the next:

$$
H = {{ open.H | tex }}
$$

At the moment, $k = {{ open.k0 }}$.

## Task

1. Find the determinant of $H$ for $k = {{ open.k0 }}$.
2. Find the value of $k$ for which $H$ is singular.
3. Put that value into $H$. The matrix then sends some vector other than the zero vector to zero: $Hv = 0$. Find one such $v$.

## What to submit

- The determinant for $k = {{ open.k0 }}$, with its sign.
- The value of $k$ that makes $H$ singular.
- $v$, its three entries from top to bottom. Every nonzero multiple of a right answer is right, and all of them pass. The zero vector does not.

## Note

By *Where the Basis Lands*, the entries of $Hv$ are the dot products of $v$ with the three rows of $H$. So what does $Hv = 0$ ask of $v$? One operation on this page makes vectors of that kind.
