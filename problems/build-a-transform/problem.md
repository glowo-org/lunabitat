---
title: Rotation, Scale, Shear, Mirror
subject: linalg
rating: 1000
tags: [linear-algebra, geometry]
similar: [columns-of-a-matrix, warp-affine]
skills: [plane-transformations]
gist: "The 2x2 matrices of plane transforms by hand, from where the basis vectors land: build a rotation, a mirror in a line through the origin and a shear, and read the scale and the angle off a similarity matrix, with y up or y down."
composer: Fable 5.2
reviewer: Opus 5.5
---
A training pipeline turns and flips every photo at random before the network sees it. A tracker reports how far an object has turned and grown between two frames. A scanner straightens slanted handwriting. Each of these uses a matrix with two rows and two columns. Formula tables list one for rotations, one for mirrors, one for shears, and each has a sign or an entry that is easy to put in the wrong place.

![Four maps of the plane, each on the letter F: dashed before, purple after. The blue and orange arrows are where $e_1$ and $e_2$ land.](figure:four_maps)

The goal of this problem is to do without the table. The columns of a matrix are the places where it sends the two basis vectors $e_1 = (1, 0)$ and $e_2 = (0, 1)$, as in *Where the Basis Lands*. So one question, asked twice, lets you write any of these matrices, and read one that a program gives you: where does $e_1$ go, and where does $e_2$ go?

You need a [matrix times a vector](concept:matrix-vector-product), the [unit circle](concept:unit-circle) with the sines and cosines of $30^\circ$ and $60^\circ$, and how to get an angle back from its tangent. Pencil and squared paper are enough: you type matrices and a few numbers into a form, and every attempt gets other numbers.

Vectors are columns, and a matrix acts on the vector to its right. Every checkpoint says which way its $y$ axis points: **up**, as on squared paper, or **down**, as in an image, where rows are counted from the top. Read that line each time: it can change from one page to the next. "Clockwise" and "rises to the right" are always as you see them, so the matrix you write depends on which way $y$ points.
