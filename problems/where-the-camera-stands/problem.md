---
title: The Transpose Leads Back
subject: linalg
rating: 1200
tags: [linear-algebra, camera, geometry]
similar: [one-map-two-bases, coordinates-in-a-basis, camera-projection, rotate-about-centre, rows-and-transposes, build-a-transform]
skills: [orthogonal-matrices, change-of-basis, camera-pose]
gist: "Orthonormal bases by hand: the test Q^T Q = I on a drifted rotation and a rotation completed from five of its entries, the inverse of a camera pose (the camera's place or the world's origin) and the direction of a ray through the transpose, the rotation and a point between two cameras, and a 2x2 patch written in the four Hadamard patterns and cut to two of them."
composer: Fable 5.2
reviewer: Opus 5.5
---
On the slanted grid of *A Grid of Your Own*, you had to solve a system of equations to find the coordinates of a point. A shortcut is tempting: take the dot product of the point with each arrow of the grid. On a slanted grid it gives the wrong numbers.

![The point $q = 2\,u_1 + u_2$ on two pairs of arrows of length 1. Each number is the dot product of $q$ with an arrow. Left: 2.6 and 2.2, not 2 and 1. Right: exactly 2 and 1.](figure:dots_hit_or_miss)

On the right the shortcut works, with nothing to solve. The two arrows have length 1, and they stand at a right angle. A basis like this is called **orthonormal**.

The axes of a camera are such a basis too. *Pinhole Camera Projection* moved a point of the world into the coordinates of a camera with a rotation and a translation:

$$
X_{\text{cam}} = R\,X_{\text{world}} + t
$$

That formula leads into the camera, and often you need the way back out. For most matrices the way back is an inverse that you have to work out. The goal of this problem is to know which matrices spare you that work, and why: when the columns are an orthonormal basis, the inverse is already there. It is the **transpose**. Every rotation is such a matrix, and image compression uses one as well.

You need the [transpose](concept:matrix-transpose) and the product $A^\top A$, as in *Points as Rows*, a [product of two matrices](concept:matrix-multiplication) with its order, as in *Order of Composition*, the [cross product](concept:cross-product), as in *Normals, Areas and Lines Through Points*, and [coordinates in a basis](concept:basis-and-dimension), as in *A Grid of Your Own*. You work by hand: you type numbers, vectors and matrices into a form, and every attempt gets other numbers.

Vectors are columns, and a matrix acts on the vector to its right. A camera has the axes of OpenCV: $x$ points right, $y$ points down and $z$ points forward, the way the camera looks. The answers are whole numbers, short decimals and small fractions; type a fraction as `2/7` and a square root as `sqrt(7)`.
