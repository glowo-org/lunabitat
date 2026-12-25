---
title: Turn, Stretch, Turn
subject: linalg
rating: 1300
tags: [linear-algebra, geometry, camera]
similar: [two-stretches-at-right-angles, bowl-trough-or-saddle, one-map-two-bases, build-a-transform, area-scale-and-inverse, warp-affine]
skills: [svd]
gist: "The singular value decomposition by hand, on the 2x2 warp between two views of a patch and a 2x3 drawing of space: the singular values from A^T A, the directions stretched most and least with the half-axes of the ellipse a circle becomes, a warp rebuilt from its turn, stretch and turn, and what a camera matrix draws longest and what it loses."
composer: Fable 5.2
reviewer: Opus 5.6
---
Take a photo of a poster, step closer and to the side, and take another. Now look at one small patch of the poster in both photos. In the second photo the patch is turned, and it is stretched more in one direction than in another.

![A patch of the poster in the first photo, with a letter on it, and the same patch in the second photo. The round region has become an ellipse.](figure:two_views)

For a patch this small the change is a map of the plane. The step $x$ from the middle of the patch becomes the step $Ax$ in the second photo. A function such as `cv2.estimateAffine2D` finds this **warp** $A$ from a few matches, next to a shift that does not matter here:

$$
A = \begin{bmatrix} 1.3 & 0.8 \\ -0.5 & 1.1 \end{bmatrix}
$$

In which direction is the patch stretched most, and how much? A detector marked a round region in the first photo: which ellipse must it look for in the second? The answers are in the four numbers, but the numbers do not show them.

*Two Stretches at Right Angles* read a symmetric matrix as two stretches along directions at a right angle. This $A$ is not symmetric, and it is nearly as simple. Every matrix turns the plane, stretches it along the two axes, and turns it again; one of the turns may come with a flip, as in a mirror. The goal of this problem is to take a matrix apart into these three steps by hand, so that you can read from any matrix how much it stretches, and in which directions.

You need the eigenvalues and the unit [eigenvectors of a symmetric matrix](concept:spectral-theorem), as in *Two Stretches at Right Angles*, and the smallest and the largest value of a [quadratic form](concept:quadratic-forms) on unit vectors, as in *Bowl, Trough or Saddle*. You type numbers, vectors and matrices into a form, and every attempt gets other numbers.

These conventions hold for the whole problem:

- Vectors are columns, written $(x, y)$ inside a sentence. $x$ goes to the right and $y$ **up**, in the photos too.
- A **unit vector** has the length 1.
- Type $\frac{3}{\sqrt{17}}$ as `3/sqrt(17)`. A decimal passes too, if it is right to four decimal places.
