---
title: A Warp, Checked
subject: linalg
rating: 1300
tags: [linear-algebra, geometry]
similar: [eliminate-by-hand, area-scale-and-inverse, count-the-solutions, lu-partial-pivoting, warp-affine]
skills: [elimination, determinant, matrix-inverse, rank-nullspace]
gist: "Gate of the linear-systems block, by hand on one affine warp: the L of the LU factorisation of the system of three point matches and one row of the warp, the signed area of a warped box and the area factor after a scaling of the output, the 2x3 matrix of the way back and the source of an output pixel, then a second estimate that went wrong, its null space and what it still fixes."
composer: Fable 5.2
reviewer: Opus 5.5
---
Two frames of a video show the same scene, a moment apart. A matcher finds a few points that appear in both. Three such matches are enough to work out an **affine warp**: the map that carries every point of one image, the source, to its place in the other, the output. Video stabilisation, image registration and data augmentation use such warps, or close relatives of them.

![An example warp. Left: a source image with three matched points. Right: the output, where they landed (green). Straight lines stay straight, and parallel lines stay parallel.](figure:overview)

This problem is the **gate** of the block *Linear systems, inverses and determinants*, the third block of the linear-algebra track. The four practice problems of the block teach. The gate does not teach: it checks, and it tells you, and the roadmap, whether you know the block well enough. If you know elimination, determinants, inverses and null spaces already, skip the practice and come straight here.

An attempt gives you one warp, found from three matches, and asks you questions about it that use what the block teaches. Nothing is explained on the way. Each question says exactly what it asks and which conventions the answer follows, and you type numbers, vectors and matrices into a form. Every attempt gets another warp, and a question may be asked in another way.

When a question does not pass, it names the skill to work on. Do the practice problem for that skill, then come back for a new warp.

A point is written by its coordinates $(x, y)$, counted from the centre of its image, and as a column when a matrix acts on it. Pencil and paper are enough: every answer is a whole number or a fraction with a small denominator.
