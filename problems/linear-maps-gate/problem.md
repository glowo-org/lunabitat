---
title: An Augmentation Pipeline
subject: linalg
rating: 1200
tags: [linear-algebra, geometry]
similar: [columns-of-a-matrix, build-a-transform, rotate-about-centre, rows-and-transposes]
skills: [matrix-vector-product, plane-transformations, matrix-multiplication, matrix-transpose]
gist: "Gate of the linear-maps block, by hand on one two-step pipeline of the plane: a matrix read off the images of two points and applied to a corner, the matrix of a turn, a mirror or a shear told in words on a screen with y down, both steps as one product, and the matrix that runs them in the other order on points stored as rows."
composer: Fable 5.2
reviewer: Opus 5.5
---
A training pipeline changes every image a little before the network sees it. It turns the image, flips it, or leans it to one side, so the network learns from many versions of one photo. This is called data augmentation, and each of these changes is a matrix.

![A small image patch through a pipeline of two steps: first a flip, then a small turn.](figure:pipeline)

This problem is the **gate** of the block *Matrices as linear maps*, the second block of the linear-algebra track. Its goal is to show whether you can work with the matrices of such a pipeline without help, so its questions come without explanations. If you know matrices as maps already, skip the practice problems of the block and start here.

An attempt gives you one pipeline for a small image patch. It has two steps, and each step is a linear map of the plane. Every attempt gets another pipeline, with other numbers and other kinds of steps.

When your answer to a question does not pass, the question names the skill to work on. Do the practice problem for that skill, then come back for a new pipeline.

The patch lies on a screen: $x$ points to the right and $y$ points **down**, the way rows of pixels are counted. The origin is at the centre of the patch, so nothing is shifted. A point is written by its coordinates $(x, y)$, and as a column when a matrix acts on it. Pencil and paper are enough: the form takes fractions, square roots and other expressions.
