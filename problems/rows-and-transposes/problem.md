---
title: Points as Rows
subject: linalg
rating: 1100
tags: [linear-algebra, geometry, camera]
similar: [columns-of-a-matrix, camera-projection, fundamental-matrix]
skills: [matrix-transpose, matrix-multiplication]
gist: "The transpose by hand: a 2x2 map applied to a table of points stored as rows, the transpose of a product from the transposes of its factors, a number built from two image points and a 3x3 matrix rewritten as a dot product, and the product of a 3x2 table with its transpose."
composer: Fable 5.2
reviewer: Opus 5.5
---
Look at three points the way numpy and OpenCV keep them: a table with **one point per row**.

![The same three points twice: as a table, one point per row, and drawn in the plane.](figure:rows_and_points)

Mathematics writes a point the other way, as a column, and puts a map on its left: $x$ goes to $Ax$. Every formula for a rotation, a camera or a warp is written like that.

Between the two habits sits one small operation, the **transpose**. It turns rows into columns. That is why vision code is full of `.T`. And a `.T` that is missing, or in the wrong place, gives numbers that look just as good as the right ones.

So it is not enough to try until the code runs. The goal of this problem is to know where each `.T` goes, and why. You take formulas written for columns, and find out what becomes of them when the data comes in rows. You do it by hand, on small whole numbers, so that you see what every step does.

You need the [dot product](concept:dot-product), and a [matrix times a vector](concept:matrix-vector-product), as in *Where the Basis Lands*. The product of two matrices and the transpose are defined on the way. You type numbers, vectors and matrices into a form, and every attempt gets new numbers.

Vectors are columns unless a page says otherwise, a point $(x, y)$ of the plane has $x$ first, and rows and columns are counted from 1.
