---
title: One Patch, Followed
subject: linalg
rating: 1400
tags: [linear-algebra, features, motion]
similar: [directions-that-stay, again-and-again, two-stretches-at-right-angles, bowl-trough-or-saddle, harris-response]
skills: [eigenvalues-and-eigenvectors, diagonalization, spectral-theorem, quadratic-forms, power-iteration]
gist: "Gate of the eigenvalue block, by hand on one patch of a tracker: the eigenvalues and eigenvectors of the warp that takes it from frame to frame, a corner of the patch five frames ahead under a second warp with the same eigenvectors, the unit eigenvectors and a layer of its structure tensor, the matrix, the smallest value and the level ellipse of a matching error, and two steps of power iteration with their Rayleigh quotient."
composer: Fable 5.2
reviewer: Opus 5.6
---
A tracker follows a small **patch** of an image through a video. Two things about the patch matter to it. From one frame to the next, the picture inside the patch changes its shape, and the tracker must know how. And the tracker must find the patch again, which it can only do when the brightness inside changes enough from pixel to pixel.

![One patch in three frames. The dashed square is the patch as it was in frame 0. The same warp takes it from each frame to the next.](figure:followed)

The tracker keeps each of these two things as a matrix with two rows and two columns: a **warp** for the change of shape, and a second matrix made from the brightness of the patch. The four numbers of such a matrix do not show what it does. Its eigenvalues and eigenvectors do.

This problem is the **gate** of the block *Eigenvalues and eigenvectors*, the sixth block of the linear-algebra track. Its goal is to show whether you can find eigenvalues and eigenvectors, and work with them, without help. So its questions come without explanations. If you know eigenvalues already, skip the practice problems of the block and start here.

An attempt gives you one patch, and every attempt gets another one. When your answer to a question does not pass, the question names the skill to work on. Do the practice problem for that skill, then come back for a new patch.

## Conventions

- Arrows and points on the patch are measured from its centre, in pixels: $x$ to the right and $y$ **down**, as in an image. Vectors are columns, and a matrix acts on the vector to its right.
- A warp $W$ turns an arrow $x$ of one frame into the arrow $Wx$ of the next frame. As long as the camera moves in the same way, the warp is the same between every two frames. The warps here are much stronger than real ones, so that the numbers stay small.
- The eigenvalues of a matrix are numbered from the largest: $\lambda_1 > \lambda_2$.
- A **unit vector** has the length 1.

Pencil and paper are enough. The form takes fractions, roots and other expressions, such as `7/3` or `5/sqrt(41)`.
