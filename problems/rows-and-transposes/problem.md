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
Look at three points the way numpy and OpenCV keep them: a table with **one point per row**. numpy counts rows from 0, so `points[0]` is the first point. The later pages count from 1, as mathematics does.

![The same three points twice: as a table, one point per row, and drawn in the plane. Each row and its point have one colour.](figure:rows_and_points)

Mathematics writes a point the other way, as a column, and puts a map on its left: $x$ goes to $Ax$. Every formula for a rotation, a camera or a warp is written like that.

Between the two habits sits one small operation, the **transpose**. It turns rows into columns. That is why vision code is full of `.T`. And a `.T` that is missing, or in the wrong place, gives numbers that look just as good as the right ones.

This problem is about the transpose, and about the product of two matrices, which you need in order to talk about it. It builds on *Where the Basis Lands*: a matrix times a vector, read by columns and by rows, and the dot product. The pages explain the product of two matrices and the transpose before you use them. You do everything by hand, with small whole numbers: you type numbers, vectors and matrices into a form, and every attempt gets new numbers.

Vectors are columns unless a page says otherwise, and a point $(x, y)$ of the plane has $x$ first. Pencil and paper are enough.
