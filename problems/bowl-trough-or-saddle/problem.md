---
title: Bowl, Trough or Saddle
subject: linalg
rating: 1300
tags: [linear-algebra, features, motion]
similar: [two-stretches-at-right-angles, harris-response, blob-moments, rows-and-transposes]
skills: [quadratic-forms, spectral-theorem]
assumes: [spectral-theorem]
gist: "A symmetric 2x2 matrix read as the surface of its quadratic form, by hand: the matrix of a matching error from three measured shifts, its smallest and largest value over unit shifts and where the smallest lies, the half-axes of its level ellipse, the eigenvalue signs of two Hessians, and SIFT's edge ratio for the one that is a blob."
composer: Fable 5.2
reviewer: Opus 5.6
---
A tracker follows a small window of an image from frame to frame. To find the window again, it tries shifts. It moves the window by $d = (u, v)$, compares each pixel with what it was before, and adds up the squared differences. That sum is the **matching error** $E(d)$. With no shift there is no error, and the tracker can only find the window again if every other shift costs something.

For small shifts, the error is very nearly one product:

$$
E(d) = d^\top M\, d
$$

This problem takes it as exact. Here $M$ is the [structure tensor](concept:structure-tensor) of the window, a symmetric matrix with two rows and two columns. So $E$ is a surface over the plane of shifts: over every shift $d$ it has the height $E(d)$.

![Three surfaces of this kind. A bowl rises in every direction. A trough stays at 0 along one line. A saddle rises in one direction and falls in another.](figure:three_surfaces)

The shape says how well the window can be tracked. On a bowl, as at a corner, every shift costs something, and the tracker finds its window again. Along the bottom of a trough, as on an edge, the window slides and nothing changes. A saddle comes from other surfaces of vision.

But $M$ is only four numbers, and they do not show which surface they make. The goal of this problem is to see the surface in the matrix: which of the three shapes it is, how steep, and in which direction. Then a detector's rule such as "keep the corners, drop the edges" says something about a surface that you can picture.

You need the eigenvalues and the unit [eigenvectors of a symmetric matrix](concept:spectral-theorem), as in *Two Stretches at Right Angles*. You work by hand: you type numbers, vectors and matrices into a form, and every attempt gets other numbers.

Vectors are columns. A shift $d = (u, v)$ moves the window $u$ pixels to the right and $v$ pixels down, so $v$ points down in the pictures. Type a root as `sqrt(34)` and a fraction as `3/4`. A decimal passes too, if it is right to four decimal places.
