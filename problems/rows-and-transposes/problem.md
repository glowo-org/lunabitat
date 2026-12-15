---
title: Points as Rows
subject: linalg
rating: 1100
tags: [linear-algebra, geometry, camera]
similar: [columns-of-a-matrix, camera-projection, fundamental-matrix]
skills: [transpose, matrix-product]
gist: "The transpose by hand: a 2x2 map applied to a table of points stored as rows, the transpose of a product from the transposes of its factors, a number built from two image points and a 3x3 matrix rewritten as a dot product, and the product of a 3x2 table with its transpose."
composer: Fable 5.2
reviewer: Opus 5.5
---
Mathematics writes a point as a column and puts a map on its left: $x$ goes to $Ax$. Every formula for a rotation, a camera or a warp is written that way. Code does not keep points that way. In numpy and OpenCV a set of points is a table with **one point per row**, so that `points[i]` is point number `i`.

Between the two habits sits one small operation, the **transpose**, which turns rows into columns. It is why vision code is full of `.T`, and why leaving one out, or putting one in the wrong place, gives numbers that look as good as the right ones.

This problem is about the transpose, and about the product of two matrices, which it cannot be told without. It builds on *Where the Basis Lands*: a matrix times a vector, read by columns and by rows, and the dot product. The first checkpoint explains the product of two matrices and the transpose before it uses them. Everything is done by hand, on small whole numbers.

There are four short checkpoints. Each asks for a number, a vector or a matrix, which you type into a form, and every attempt draws other numbers.

1. **Checkpoint 1**: a table of points and a map of the plane.
2. **Checkpoint 2**: two matrices that you only see transposed.
3. **Checkpoint 3**: a point in each of two photos, and a matrix between them.
4. **Checkpoint 4**: a table with more rows than columns.

A checkpoint opens once the one before it is accepted. After each, a short page looks back at what your numbers mean, and the last one shows where vision meets the transpose.

Vectors are columns unless a page says otherwise, and a point $(x, y)$ of the plane has $x$ first. Pencil and paper are enough.
