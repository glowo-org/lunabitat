---
title: Rotation, Scale, Shear, Mirror
subject: linalg
rating: 1000
tags: [linear-algebra, geometry]
similar: [columns-of-a-matrix, warp-affine]
skills: [transforms-2d]
gist: "The 2x2 matrices of plane transforms by hand, from where the basis vectors land: build a rotation, a mirror in a line through the origin and a shear, and read the scale and the angle off a similarity matrix, with y up or y down."
composer: Fable 5.2
reviewer: Opus 5.5
---
A training pipeline turns and flips every photo at random before the network sees it. A tracker reports how far an object has turned and grown between two frames. A scanner straightens slanted handwriting. Each of these uses a matrix with two rows and two columns. Formula tables list one for rotations, one for mirrors, one for shears, and each has a sign or an entry that is easy to put in the wrong place.

![The four maps of this problem, each on the letter F: dashed before, purple after. The blue and orange arrows are where $e_1$ and $e_2$ land.](figure:four_maps)

You do not need the table. *Where the Basis Lands* showed that the columns of a matrix are the places where it sends the two basis vectors $e_1 = (1, 0)$ and $e_2 = (0, 1)$. So you can write the matrix of any map that keeps the origin in place and the grid lines straight, parallel and evenly spaced by asking one question twice: where does $e_1$ go, and where does $e_2$ go? In this problem you do that by hand, for the four transforms vision uses most.

There are four short checkpoints. Each asks for a matrix or a few numbers, which you type into a form, and every attempt gets other numbers.

1. **Checkpoint 1**: a turn.
2. **Checkpoint 2**: a mirror.
3. **Checkpoint 3**: two matrices that a program hands you.
4. **Checkpoint 4**: a slant.

A checkpoint opens once the one before it is accepted. After each one, a short page shows what your matrix does. The last one shows where vision builds and reads matrices in this way.

Two conventions hold everywhere. Vectors are columns, and a matrix acts on the vector to its right. And every checkpoint says which way its $y$ axis points: **up**, as on squared paper, or **down**, as in an image, where rows are counted from the top. Read that line each time, because it can change from one checkpoint to the next. When a page says "clockwise" or "rises to the right", the matrix you write depends on which way $y$ points.

You should know the sines and cosines of $30^\circ$ and $60^\circ$, and how to find a point on the unit circle. Pencil and squared paper are enough.
