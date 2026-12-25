---
title: A Warp, Checked
subject: linalg
rating: 1300
tags: [linear-algebra, geometry]
similar: [eliminate-by-hand, area-scale-and-inverse, count-the-solutions, lu-partial-pivoting, warp-affine]
skills: [gaussian-elimination, determinant, matrix-inverse, null-space, column-space-and-rank]
gist: "Gate of the linear-systems block, by hand on one affine warp: the L of the LU factorisation of the system of three point matches and one row of the warp, the signed area of a warped box and the area factor after a scaling of the output, the 2x3 matrix of the way back and the source of an output pixel, then a second estimate that went wrong, its null space and what it still fixes, and on a third frame a basis of the column space of a singular matrix and the one value of an open entry for which it reaches a right-hand side."
composer: Fable 5.2
reviewer: Opus 5.5
---
Two frames of a video show the same scene, a moment apart. A matcher finds a few points that appear in both. Three such matches are enough to work out an **affine warp**: a map that keeps parallel lines parallel, and carries every point of one image, the source, to its place in the other, the output. Video stabilisation uses such warps to hold a shaky picture still.

![An example warp. Left: a source image with three matched points. Right: the output, where they landed (green).](figure:overview)

This problem is the **gate** of the block *Linear systems, inverses and determinants*, the third block of the linear-algebra track. Its goal is to show whether you can do the linear algebra of such a warp without help, so its questions come without explanations. If you know linear systems already, skip the practice problems of the block and start here.

An attempt gives you one warp, found from three matches. Every attempt gets another warp, and a question may be asked in another way.

When your answer to a question does not pass, the question names the skill to work on. Do the practice problem for that skill, then come back for a new warp.

A point is written by its coordinates $(x, y)$, counted from the centre of its image, and as a column when a matrix acts on it. Pencil and paper are enough. Every answer is a whole number or a fraction with a small denominator, and it must be exact: type a fraction as it is, for example `7/3`.
