---
title: The Shape of a Cloud
subject: probability
rating: 1200
tags: [linear-algebra, geometry, shape, moments]
similar: [bowl-trough-or-saddle, blob-moments, rows-and-transposes, two-stretches-at-right-angles]
skills: [covariance-matrix]
after_ac: [principal-direction]
gist: "The covariance matrix of a small cloud of points, by hand: the mean and the matrix of a few keypoints, the variance of the cloud along two given directions, its largest and smallest variance with the half-axes of its ellipse, and the long axis of a blob of pixels with the ratio of its two variances."
composer: Fable 5.2
reviewer: Opus 5.6
---
A tracker follows an object through a video. In every frame it finds the object again by its **keypoints**: small spots, such as corners, that it can match from one frame to the next.

![The keypoints that were matched on one object, in two frames of a video.](figure:two_frames)

Look at the two frames. In the second one the object is further to the right, it is larger, and it has turned. You see that at once. The tracker has only two lists of points, and they are not even equally long: some keypoints are lost on the way, and new ones are found. No single point tells it where the object is or how it lies.

The cloud as a whole does: where it is, how wide it is, and which way it lies. The goal of this problem is to put a cloud of points, however many, into five numbers that say this: two for where it is, and three for how wide it is and which way it lies. You find them by hand, and you learn to read them.

Vision meets such clouds all the time: the pixels of a shape, the colours of an object, the places where a tracker expects its target in the next frame.

You need the [variance](concept:variance) of a list of numbers, and the [quadratic form](concept:quadratic-forms) $x^\top M x$ of a symmetric matrix, with its [eigenvalues and eigenvectors](concept:spectral-theorem), as in *Bowl, Trough or Saddle*. You type numbers, vectors and matrices into a form, and every attempt gets another cloud.

These conventions hold for the whole problem:

- A point is $(x, y)$, in pixels: $x$ goes to the right and $y$ **down**, as in an image. A table of points has one point per row. Vectors are columns.
- Every mean and every variance divides by $N$, the number of points, and never by $N - 1$.
- Type a fraction as `23/4` and a root as `sqrt(23)`. A decimal passes too, if it is right to four decimal places.
