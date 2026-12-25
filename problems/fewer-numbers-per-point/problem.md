---
title: Fewer Numbers per Point
subject: probability
rating: 1400
tags: [linear-algebra, color, geometry, 3d]
similar: [the-shape-of-a-cloud, a-few-layers-are-enough, one-map-two-bases, lines-that-almost-meet, best-fit-by-hand, ransac-line, kmeans-colors]
skills: [principal-component-analysis, covariance-matrix]
gist: "Principal component analysis by hand: the first principal direction of a small cloud of chroma points with its variance and its share of the total, every point kept as one score and rebuilt from it with the mean squared error, a pixel's coordinates in the eigen-axes of a colour covariance matrix and a step along the first, and the plane of best fit through six noisy points of space with their root mean square distance."
composer: Fable 5.2
reviewer: Opus 5.6
---
A pixel of a colour photo is three numbers: red, green and blue. So the pixels of a photo are a cloud of points in space, one point for every pixel.

![The pixels of one photo as points: red, green and blue are the three edges of a cube. Each point is drawn in its own colour.](figure:colour_cloud)

Look at the cloud. It does not fill the cube. It is long and thin: where a pixel has more red, it mostly has more green and more blue too, because light and shadow change all three together. Along the cloud, the place of a pixel says a lot about it. Across the cloud, it says very little.

So three numbers per pixel are more than this photo needs. *Same Map, Other Axes* used better axes: one for brightness and two for colour. But those were fixed in advance, for all photos at once. Here the cloud chooses its own axes.

The goal of this problem is to find the few directions along which the points of a cloud differ most, and to know exactly what is lost when a point keeps only its numbers along those. The method is called **principal component analysis**, PCA for short.

Vision uses it wherever a point has more numbers than it needs: for the colours of pixels, for small patches of an image, for the descriptors of keypoints, and for points of space that lie almost on a plane.

You need the [covariance matrix](concept:covariance-and-correlation) of a cloud of points and the variance of the cloud along a direction, both as in *The Shape of a Cloud*. You also need the unit [eigenvectors of a symmetric matrix](concept:spectral-theorem), as in *Two Stretches at Right Angles*. You type numbers and vectors into a form, and every attempt gets other numbers.

These conventions hold for the whole problem:

- A table of points has one point per row. Vectors are columns, written $(x, y)$ inside a sentence.
- Every mean and every variance divides by $N$, the number of points, and never by $N - 1$.
- A **unit vector** has the length 1. Type an entry with a square root as it is, for example `3/sqrt(34)`, and a fraction as `5/8`. A decimal passes too, if it is right to four decimal places.
