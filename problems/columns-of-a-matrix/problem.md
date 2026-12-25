---
title: Where the Basis Lands
subject: linalg
rating: 800
tags: [linear-algebra, geometry, color]
similar: [rgb-to-gray, mix-two-colours]
skills: [matrix-vector-product, plane-transformations]
gist: "A matrix read by hand as a map: a matrix times a vector, the 2x2 matrix of a map of the plane, what a 3x3 colour-correction matrix does to one input and for one output, and the matrix of a drawing from space to paper."
composer: Fable 5.2
reviewer: Opus 5.5
---
Rotate a photo. Correct the colours of a raw sensor. Project a scene onto an image. Each of these is a **matrix** times a vector, once for every pixel or point.

![One matrix, applied to every point of the sheet: the house and the grid under it move together.](figure:house)

Vision code is full of matrices, but all you see there is a table of numbers, not what it does to the picture. The goal of this problem is to read that table: to know what its numbers stand for, so that you see what a matrix does without computing anything, and can write one yourself.

This is the first problem on matrices. You need [linear combinations](concept:linear-combinations), as in *Mixing Two Colours*, and the [dot product](concept:dot-product), as in *Nearest by Distance, Nearest by Angle*. You do everything by hand, with small whole numbers, and type the answers into a form. Every attempt gets new numbers.

Vectors are columns, but inside a sentence they are written like points, $(x, y)$, to save space. In the plane, $x$ goes to the right and $y$ up.
