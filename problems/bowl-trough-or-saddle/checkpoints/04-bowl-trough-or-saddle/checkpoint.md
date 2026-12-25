---
title: Bowl, trough or saddle
kind: answer
fields: [lams_a, lams_b, edge]
label_lams_a: "The two eigenvalues of $H_A = {{ HA | tex }}$, in either order"
label_lams_b: "The two eigenvalues of $H_B = {{ HB | tex }}$, in either order"
label_edge: "$\dfrac{(\operatorname{tr} H)^2}{\det H}$ for the Hessian $H$ of the keypoint that is a blob"
up_to_lams_a: order
up_to_lams_b: order
---
A **blob** is a spot darker or brighter than what is around it. A blob detector turns an image into a **response** $D$: a number per pixel that is lowest in the middle of a dark blob and highest in the middle of a bright one. (The response of SIFT, a well-known keypoint detector, has the opposite sign. The test below is the same.)

As a first, quick test it marks every pixel where $D$ is lower, or higher, than at its four neighbours: left, right, above and below. These pixels are the **keypoints**.

At a keypoint the response is nearly level, so around it, at the offset $d = (x, y)$, it is

$$
D(d) \approx D(0) + \tfrac{1}{2}\, d^\top H\, d
$$

$H$ is a symmetric matrix, the **Hessian** of $D$ at the keypoint. It holds the second derivatives of $D$: how the slope changes along $x$, along $y$, and from one to the other. The detector gets them from differences of $D$ between neighbouring pixels. So around a keypoint the response is a quadratic form again. But this one is not a sum of squares, and it can be negative.

The quick test lets through keypoints that are not blobs. At a blob, the surface $d^\top H\, d$ is a bowl, upright or upside down: from the keypoint it goes the same way, up or down, in every direction.

## Your keypoints

$$
H_A = {{ HA | tex }} \qquad H_B = {{ HB | tex }}
$$

![The response around each keypoint, from dark (low) to bright (high), with $x$ to the right and $y$ down. The framed square is the keypoint.](figure:two_patches)

One of your two keypoints is a blob, and the other is not.

## Task

1. Find the eigenvalues of $H_A$.
2. Find the eigenvalues of $H_B$.
3. For the keypoint that is a blob, compute the number that SIFT tests next, from the trace of its Hessian (the sum of the diagonal entries) and its determinant:

$$
\frac{(\operatorname{tr} H)^2}{\det H}
$$

## What to submit

- The two eigenvalues of each Hessian, in either order, with their signs.
- $(\operatorname{tr} H)^2 / \det H$ of the blob: one number. You need not reduce it: you may type `13^2/7`.
