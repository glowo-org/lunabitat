---
title: One Colour Cluster, Checked
subject: linalg
rating: 1400
tags: [linear-algebra, color, matching]
similar: [the-shape-of-a-cloud, fewer-numbers-per-point, distance-in-units-of-spread, eigen-patches, find-red-dot]
skills: [covariance-matrix, pca, whitening]
gist: "Gate of the block on covariance and principal components, by hand on one cluster of an object's colour in the chroma plane: the mean and the covariance matrix of its samples, the first principal direction with its share of the variance and a new pixel rebuilt from its one score, and the symmetric whitening matrix with the squared Mahalanobis distances of two pixels of a new frame."
composer: Fable 5.2
reviewer: Opus 5.6
---
A tracker must find one object again in every new frame of a video: a ball, a toy, a marker on a robot. Its simplest clue is the colour of the object. In the first frame somebody marks the object, and the tracker takes a few of its pixels as **samples**.

The samples do not all have one colour. Light, shadow and the surface change the colour a little from pixel to pixel. So the samples are a small cloud of points, the **colour cluster** of the object. For every pixel of a new frame the tracker then asks: does this colour belong to the cluster?

![The samples of an object's colour (dots) and three pixels of a new frame (squares), each drawn in its own colour.](figure:cluster)

This problem is the **gate** of the block *Covariance and principal components*, the eighth and last block of the linear-algebra track. Its goal is to show whether you can put such a cluster into a few numbers, and work with them, without help. So its questions come without explanations. If you know covariance matrices and principal components already, skip the practice problems of the block and start here.

An attempt gives you one cluster, and every attempt gets another one. When your answer to a question does not pass, the question names the skill to work on. Do the practice problem for that skill, then come back for a new cluster.

## Conventions

- The colour of a pixel is given by its **chroma**: a point $(a, b)$, which is what is left of the colour when the brightness is taken away. The number $a$ grows from green towards red, and $b$ grows from blue towards yellow. A grey pixel has the chroma $(0, 0)$. The figures draw $a$ to the right and $b$ upwards.
- A table of samples has one sample per row. Vectors are columns, written $(a, b)$ inside a sentence.
- Every mean, every variance and every covariance divides by $N$, the number of samples, and never by $N - 1$.
- A **unit vector** has the length 1.

Pencil and paper are enough. The form takes fractions, roots and other expressions, such as `47/5` or `3/sqrt(34)`.
