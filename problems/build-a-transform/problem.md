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
A training pipeline turns and flips every photo at random before the network sees it. A tracker reports how far an object has turned and grown between two frames. A scanner straightens slanted handwriting. Behind each of these is a matrix with two rows and two columns, and a table of formulas that lists them all: one for rotations, one for mirrors, one for shears, each with a sign or an entry that is easy to put in the wrong place.

You do not need the table. *Where the Basis Lands* showed that the columns of a matrix are the places where it sends the two basis vectors $e_1 = (1, 0)$ and $e_2 = (0, 1)$. So any map of the plane that keeps the grid lines straight, parallel and evenly spaced has a matrix you can write down after asking one question twice: where does $e_1$ go, and where does $e_2$ go? This problem does that, by hand, for the four transforms vision uses most.

There are four short checkpoints. Each asks for a matrix or a few numbers, which you type into a form, and every attempt draws other numbers.

1. **Checkpoint 1**: a turn.
2. **Checkpoint 2**: a mirror.
3. **Checkpoint 3**: two matrices that a program hands you.
4. **Checkpoint 4**: a slant.

A checkpoint opens once the one before it is accepted. After each, a short page looks back at what your matrix does, and the last one shows where vision builds and reads matrices in this way.

Two conventions hold throughout. Vectors are columns, and a matrix acts on the vector to its right. And every checkpoint says which way its $y$ axis points: **up**, as on squared paper, or **down**, as in an image, where rows are counted from the top. Read that line each time, because it may change from one checkpoint to the next, and wherever a direction is described as you see it, the answer depends on it.

You should know the sines and cosines of $30^\circ$ and $60^\circ$, and how to find a point on the unit circle. Pencil and squared paper are enough.
