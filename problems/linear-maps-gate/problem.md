---
title: An Augmentation Pipeline
subject: linalg
rating: 1200
tags: [linear-algebra, geometry]
similar: [columns-of-a-matrix, build-a-transform, rotate-about-centre, rows-and-transposes]
skills: [matrix-vector, transforms-2d, matrix-product, transpose]
gist: "Gate of the linear-maps block, by hand on one two-step pipeline of the plane: a matrix read off the images of two points and applied to a corner, the matrix of a turn, a mirror or a shear told in words on a screen with y down, both steps as one product, and the matrix that runs them in the other order on points stored as rows."
composer: Fable 5.2
reviewer: Opus 5.5
---
This is the **gate** of the block *Matrices as linear maps*, the second block of the linear-algebra track. The block's four practice problems teach. This one only asks: it is here to tell you, and the roadmap, whether the block is yours. If you know matrices as maps already, come straight here and skip the practice.

An attempt hands you one augmentation pipeline: two linear maps of the plane that a training loop applies to an image patch, one after the other. The origin is at the centre of the patch, so nothing is shifted. Four questions are put to the pipeline, one for each skill of the block. Nothing is explained on the way. Each checkpoint states its question and the conventions its answer depends on, and you type numbers into a form. Every attempt draws another pipeline: other numbers, another kind of step, another way of telling it.

1. **Checkpoint 1, a matrix times a vector**: a map known only from points it moves, and where it sends one more. Practice problem: *Where the Basis Lands*.
2. **Checkpoint 2, transforms of the plane**: the matrix of a map that is told in words. Practice problem: *Rotation, Scale, Shear, Mirror*.
3. **Checkpoint 3, the product of two matrices**: two steps as one matrix. Practice problem: *Order of Composition*.
4. **Checkpoint 4, the transpose**: the two steps once more, for points kept the way code keeps them. Practice problem: *Points as Rows*.

A checkpoint opens once the one before it is accepted, and a short page after each says what your numbers showed. A checkpoint that will not go through names the skill to work on: do the practice problem listed beside it, then come back for another pipeline.

A point is written by its coordinates $(x, y)$, and as a column when a matrix acts on it. Each checkpoint says how its matrix is laid out, and which way the $y$ axis points where the answer depends on it. Pencil and paper are enough: every answer has an exact value.
