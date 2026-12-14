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
This is the **gate** of the block *Linear systems, inverses and determinants*, the third block of the linear-algebra track. The block's four practice problems teach. This one only asks: it is here to tell you, and the roadmap, whether the block is yours. If you know elimination, determinants, inverses and null spaces already, come straight here and skip the practice.

An attempt hands you one affine warp between two images. It is found from three point matches, and then it is checked: what it does to areas, how it is run backwards, and what is left when an estimate goes wrong. Four questions, one for each skill of the block. Nothing is explained on the way. Each checkpoint states its question and the conventions its answer depends on, and you type numbers, vectors and matrices into a form. Every attempt draws another warp, and may put a question another way.

1. **Checkpoint 1, elimination**: three matches, and the system they make. Practice problem: *Three Matches, One Affine Map*.
2. **Checkpoint 2, the determinant**: the warp and the area of what it moves. Practice problem: *Undoing a Warp*.
3. **Checkpoint 3, the inverse**: the warp run backwards. Practice problem: *Undoing a Warp*.
4. **Checkpoint 4, rank and null space**: a second estimate, with something wrong in it. Practice problem: *None, One or a Line of Them*.

A checkpoint opens once the one before it is accepted, and a short page after each says what your numbers showed. A checkpoint that will not go through names the skill to work on: do the practice problem listed beside it, then come back for another warp.

A point is written by its coordinates $(x, y)$, and as a column when a matrix acts on it. Each checkpoint says how its matrices are laid out, and how a signed quantity gets its sign. Pencil and paper are enough: every answer is a whole number or a fraction with a small denominator.
