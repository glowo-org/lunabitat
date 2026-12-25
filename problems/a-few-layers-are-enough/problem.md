---
title: A Few Layers Are Enough
subject: linalg
rating: 1300
tags: [linear-algebra, svd, filtering, separable]
similar: [turn-stretch-turn, two-stretches-at-right-angles, where-the-camera-stands, gaussian-blur, what-a-fit-can-reach]
skills: [low-rank-approximation, svd]
assumes: [svd]
gist: "Low-rank approximation by hand: a striped 3x3 patch split into a column times a row, the closest one-layer patch to a 2x3 patch with its squared error and the share it keeps, a pixel and the errors of 1, 2 and 3 layers for a 4x4 patch stored as layers, and the best separable stand-in for a symmetric 3x3 kernel."
composer: Fable 5.2
reviewer: Opus 5.6
---
Look at a patch of striped cloth under a lamp. Every row of the patch shows the same stripes. The rows differ in one thing only: how much light falls on them.

![A patch of three rows and four columns. Each pixel is the light on its row times the stripe of its column.](figure:column_times_row)

Such a patch is cheap to keep. Store the stripes once, as a row, and the light on each row, as a column: 7 numbers for 12 pixels. For a patch of 64 by 64 pixels it is 128 numbers in the place of 4096. A table of numbers that is one column times one row is a **layer**.

The weights of a [filter](concept:cross-correlation) are a table of numbers too. When that table is a layer, the filter runs much faster.

The trouble is that a patch of a real photo is not one layer, and the weights of many useful filters are not one layer either. But every table of numbers is a **sum** of layers. The singular value decomposition finds them, and it gives each layer a strength, its singular value. Often a few strong layers hold nearly all of the table. The goal of this problem is to cut a table down to its strongest layers, and to know exactly what the cut costs.

You need the [singular value decomposition](concept:svd) of a small matrix by hand, as in *Turn, Stretch, Turn*, and the [eigenvectors of a symmetric matrix](concept:symmetric-eigen), as in *Two Stretches at Right Angles*. You type numbers, vectors and matrices into a form, and every attempt gets other numbers.

These conventions hold for the whole problem:

- Vectors are columns, and $v^\top$ is the vector $v$ written as a row. The rows of a table are counted from the top and its columns from the left, both from 1.
- In a patch, a larger number is a brighter pixel.
- Every answer is exact: type a fraction as `5/7` and a square root as `sqrt(29)`.
