---
title: One entry still open
kind: answer
fields: [det, k, v]
label_det: "The determinant of $H = {{ open.H | tex }}$ for $k = {{ open.k0 }}$"
label_k: "The value of $k$ for which $H$ is singular"
label_v: "With that value of $k$ in $H$: a vector $v$, not the zero vector, with $Hv = 0$, its three entries from top to bottom. Any nonzero multiple passes"
up_to_v: scale
---
A matrix with three rows and three columns maps space to space. It sends the unit cube to the slanted box on its three columns. Its **determinant** is the volume of that box, with a sign, and the matrix multiplies every volume by it.

## The volume of a slanted box

![The box on $a$, $b$ and $c$. The cross product $b \times c$ (purple) is perpendicular to the base (gray), and the dashed line is the height.](figure:slanted_box)

The volume is the area of the base times the height. The [cross product](concept:cross-product) $b \times c$ is perpendicular to the base, and its length is the area of the base. The dot product with $a$ multiplies that area by how far $a$ reaches along $b \times c$, which is the height:

$$
\text{volume, with a sign} = a \cdot (b \times c)
$$

This number is the **triple product** of $a$, $b$ and $c$. Two facts about it, without proof:

- Any face of the box can be the base: $a \cdot (b \times c) = b \cdot (c \times a) = c \cdot (a \times b)$. Swapping two of the three vectors changes the sign and nothing else.
- The three **rows** of a matrix give the same number as its three columns.

So, with $r_1$, $r_2$ and $r_3$ for the rows of a matrix $H$:

$$
\det H = r_1 \cdot (r_2 \times r_3)
$$

When the determinant is 0, the box is flat. The matrix presses the whole of space into a plane, or into something even smaller, and many points land on the same place. Such a matrix has no inverse, and it is called **singular**.

## Your matrix

Two photos of a flat scene, such as a poster, are related by a matrix with three rows and three columns. *Homography from Point Matches* estimates one from matched points. Suppose an estimator has settled eight of the nine entries, but one entry, $k$, still changes from one iteration to the next:

$$
H = {{ open.H | tex }}
$$

At the moment, $k = {{ open.k0 }}$.

## What to submit

- The determinant of $H$ for $k = {{ open.k0 }}$, with its sign.
- The value of $k$ for which $H$ is singular.
- With that value in $H$, the matrix sends some vector other than the zero vector to zero: $Hv = 0$. Give one such $v$, its three entries from top to bottom. Every nonzero multiple of a right answer passes.

## Note

The entries of $Hv$ are the dot products of $v$ with the three rows of $H$. So what does $Hv = 0$ ask of $v$? One operation on this page makes vectors of that kind.
