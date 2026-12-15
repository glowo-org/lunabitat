---
title: None, One or a Line of Them
subject: linalg
rating: 1300
tags: [linear-algebra, geometry]
similar: [eliminate-by-hand, cross-product-lines, homography-dlt]
skills: [rank-nullspace, homogeneous-coordinates]
gist: "Rank and null space by hand: the reduced row echelon form of three image lines, bases of the null spaces of lines and of points in space, the right-hand side a singular system needs, and its whole solution set as one solution plus the null space."
composer: Fable 5.2
reviewer: Opus 5.5
---
Three lane markings should run together in one vanishing point. Three points measured in space should fix a plane. Four point matches should fix a homography. Behind each of these stands a small system of linear equations, and before any code solves it, one question decides what the code is worth: **how many solutions are there?** None, exactly one, or a whole family of them?

Counting the equations does not answer it. Three equations can say the same thing twice, and then they leave more freedom than they seem to. Or they can contradict each other, and then nothing satisfies them. What counts is how many of the equations are independent, and elimination is the tool that finds out.

This is the third problem of the block on linear systems. It builds on the elimination of *Three Matches, One Affine Map*, and on the pixels $(x, y, 1)$ and lines $(a, b, c)$ of *Normals, Areas and Lines Through Points*. And it starts where *Undoing a Warp* stopped. That problem found a matrix that sends a vector to zero, so that no map leads back, and it left two questions open: how much such a matrix throws away, and what that does to the solutions of a system of equations.

Three things are new here: elimination carried on to a form that can be read at a glance, matrices that send more than one direction to zero, and systems with a right-hand side that is not zero. Everything is done by hand.

## Checkpoints

There are four. Each asks for numbers, vectors or a matrix, which you type into a form, and every attempt draws other numbers.

1. **Checkpoint 1**: three lines of an image, and elimination carried to its end.
2. **Checkpoint 2**: the vectors that a matrix sends to zero.
3. **Checkpoint 3**: three samples of a stereo camera, one of them missing.
4. **Checkpoint 4**: the same three pixels in two later frames.

A checkpoint opens once the one before it is accepted. After each, a short page looks back at what your numbers mean, and the last one shows where vision counts solutions in the same way.

Vectors are columns, and a matrix acts on the vector to its right. A pixel is $(x, y)$ with $x$ to the right and $y$ down, though no answer depends on which way $y$ points.

The numbers are whole or fractions with small denominators. Keep the fractions as fractions. Pencil and paper are enough.
