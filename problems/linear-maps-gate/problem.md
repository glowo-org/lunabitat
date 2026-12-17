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
A training pipeline changes every image a little before the network sees it. It turns the image, flips it, or leans it to one side, so the network learns from many versions of one photo. This is called data augmentation. Here the pipeline works on a small image patch, in two steps. Each step is a linear map of the plane, and the origin is at the centre of the patch, so nothing is shifted.

![A patch through a two-step pipeline: first a flip, then a small turn. The origin stays at the centre of the patch.](figure:pipeline)

This problem is the **gate** of the block *Matrices as linear maps*, the second block of the linear-algebra track. The four practice problems of the block teach. The gate does not teach. It checks whether the block is yours, and tells you and the roadmap. If you know matrices as maps already, skip the practice and come straight here.

An attempt gives you one pipeline. Then it asks you questions about its two steps, with what the block teaches. Nothing is explained on the way. Each question says exactly what it asks and which conventions the answer follows, and you type numbers into a form. Every attempt gets another pipeline: other numbers, another kind of step, another way of saying it.

When your answer to a question does not pass, the page names the skill to work on. Do the practice problem for that skill, then come back for a new pipeline.

The patch lies on a screen: $x$ points to the right and $y$ points **down**, the way rows of pixels are counted. A point is written by its coordinates $(x, y)$, and as a column when a matrix acts on it. Pencil and paper are enough: every answer has an exact value.
