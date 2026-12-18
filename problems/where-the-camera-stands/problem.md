---
title: The Transpose Leads Back
subject: linalg
rating: 1200
tags: [linear-algebra, camera, geometry]
similar: [one-map-two-bases, coordinates-in-a-basis, camera-projection, rotate-about-centre, rows-and-transposes, build-a-transform]
skills: [orthogonal-matrix, change-of-basis]
gist: "Orthonormal bases by hand: the test Q^T Q = I on a drifted rotation and a rotation completed from five of its entries, the inverse of a camera pose (the camera's place or the world's origin) and the direction of a ray through the transpose, the rotation and a point between two cameras, and a 2x2 patch written in the four Hadamard patterns and cut to two of them."
composer: Fable 5.2
reviewer: Opus 5.5
---
*A Grid of Your Own* had a shortcut that failed. You wanted the coordinates of a point on a slanted grid, and it was tempting to take the dot product of the point with each basis vector. The numbers came out wrong, and you had to solve a system of equations.

![The same point $q = 2\,u_1 + u_2$ on two pairs of arrows of length 1. The dashed lines are dropped from $q$ at right angles onto the two directions, and each number says how far along the arrow its dashed line lands: that number is the dot product of $q$ with the arrow. Left: the dot products are 2.6 and 2.2, not 2 and 1. Right: they are exactly 2 and 1.](figure:dots_hit_or_miss)

Look at the right picture. Its two arrows have length 1, and they stand at a right angle. On such a pair the shortcut works: the coordinates of $q$ are $q \cdot u_1$ and $q \cdot u_2$, with nothing to solve. A basis like this is called **orthonormal**.

Put the vectors of an orthonormal basis into the columns of a matrix. Then to find coordinates in that basis you take dot products with the columns, and that is a product with the **transpose** of the matrix. In *Same Map, Other Axes* you had to work out $P^{-1}$ before you could change coordinates. For these matrices the inverse is already there: it is the transpose.

Every rotation is such a matrix. So this problem is mostly about cameras. *Pinhole Camera Projection* moved a point of the world into the coordinates of a camera with a rotation and a translation:

$$
X_{\text{cam}} = R\,X_{\text{world}} + t
$$

That formula leads into the camera. Sooner or later you need the way back out of it, and for a rotation that costs nothing.

Orthonormal bases appear far from cameras too, for instance in image compression.

You need the transpose and the product $A^\top A$ (*Points as Rows*), the cross product (*Normals, Areas and Lines Through Points*), a product of two matrices with its order (*Order of Composition*), and coordinates in a basis (*A Grid of Your Own*). You work by hand: you type numbers, vectors and matrices into a form, and every attempt gets other numbers.

Three conventions hold everywhere. Vectors are columns, and a matrix acts on the vector to its right. A camera has the axes of OpenCV: $x$ points right, $y$ points down and $z$ points forward, the way the camera looks. The answers are whole numbers, short decimals and small fractions; type a fraction as `2/7` and a square root as `sqrt(7)`.
