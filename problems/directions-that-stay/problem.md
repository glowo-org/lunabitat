---
title: Directions That Stay
subject: linalg
rating: 1100
tags: [linear-algebra, geometry, camera]
similar: [one-map-two-bases, count-the-solutions, area-scale-and-inverse, where-the-camera-stands]
skills: [eigenvalues-and-eigenvectors]
gist: "Eigenvalues and eigenvectors by hand: which of two arrows a 2x2 warp only stretches and by what factor, its characteristic polynomial and both eigenvalues, an eigenvector of each as a null space, and the axis and the cosine of the angle of a 3x3 rotation."
composer: Fable 5.2
reviewer: Opus 5.6
---
Two frames of a video show the same wall a moment apart. The camera has moved, so the picture has changed a little. For a small patch of the image, a tracker writes that change as a **warp**, a 2x2 matrix $A$: an arrow $x$ drawn on the patch in the first frame becomes the arrow $Ax$ in the second frame.

![One map and five arrows, before the map (dashed or faint) and after it.](figure:stay_or_turn)

Look at what one such map does to five arrows. On the left, three arrows are turned: each one points another way afterwards. On the right, two arrows stay on their own lines. One becomes two and a half times as long, the other keeps its length.

Along the directions that stay, a map is easy to read. *Same Map, Other Axes* drew a grid along two of them, and there the map was one stretch along each. That time the directions were given to you. A matrix does not show them: its four numbers look like any others.

The goal of this problem is to find, from the matrix alone, the directions that a map keeps. Once you have them, you can say in a few words what the map does: two stretches for a warp, one axis for a camera that turns.

You need the [determinant](concept:matrix-inverse) of a 2x2 matrix, as in *Undoing a Warp*, the [null space](concept:null-space) of a matrix, as in *None, One or a Line of Them*, and the matrix of a [turn of the plane](concept:plane-transformations), as in *Rotation, Scale, Shear, Mirror*. You type numbers and vectors into a form, and every attempt gets other numbers. The warps are much stronger than real ones, so that you can work by hand with small whole numbers.

Vectors are columns, and a matrix acts on the vector to its right. A **direction** is a line through the origin: an arrow and all its multiples, the negative ones too. Type a fraction as `3/4`.
