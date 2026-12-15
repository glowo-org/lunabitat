---
title: Where the Basis Lands
subject: linalg
rating: 800
tags: [linear-algebra, geometry, color]
similar: [rgb-to-gray, mix-two-colours]
skills: [matrix-vector, transforms-2d]
gist: "A matrix read by hand as a map: a matrix times a vector, the 2x2 matrix of a map of the plane, what a 3x3 colour-correction matrix does to one input and for one output, and the matrix of a drawing from space to paper."
composer: Fable 5.2
reviewer: Opus 5.5
---
Rotate a photo. Correct the colours of a raw sensor. Project a scene onto an image. Run one layer of a network. Each of these is a **matrix** times a vector, done once for every pixel or every point.

![One matrix, applied to every point of the sheet: the house and the grid under it move together.](figure:house)

Vision code is full of matrices, and most of them are easier to read than to compute. If you know where to look, you can see what a matrix does without computing anything.

This problem shows you where to look. It is the first problem on matrices of the linear-algebra track. You need two things from the vector problems: linear combinations (*Mixing Two Colours*) and the dot product. You do everything by hand, with small whole numbers: you type a few numbers into a form, and every attempt gets new numbers.

Vectors are written as columns. Points are written by their coordinates, such as $(x, y)$, with $x$ to the right and $y$ up. The pages draw the pictures for you; for the rest, pencil and squared paper are enough.
