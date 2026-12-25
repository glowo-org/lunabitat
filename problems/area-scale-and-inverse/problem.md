---
title: Undoing a Warp
subject: linalg
rating: 1200
tags: [linear-algebra, geometry]
similar: [eliminate-by-hand, build-a-transform, cross-product-lines, warp-affine]
skills: [determinant, matrix-inverse]
gist: "Determinants and inverses by hand: the signed area scale of a 2x2 map and of a chain of maps, the inverse of a 2x3 affine map as a 2x3 matrix, and the entry at which a 3x3 matrix turns singular, through the triple product of its rows."
composer: Fable 5.2
reviewer: Opus 5.5
---
To turn or stretch a photo, a library does not push each pixel of the photo to its new place: that would leave holes in the result. Instead it walks over the pixels of the result and asks each one: where did you **come from**? So to warp an image with a map, you need a second map, the one that leads back.

Not every map has a way back. Look at these three. The first makes the letter larger. The second mirrors it. The third presses the whole plane flat onto a line: many points land on the same place, so no map can send each of them back.

![Three maps on the letter F: dashed before, purple after. The shaded parallelogram is what the map makes of the unit square, and the arrows are the two columns of its matrix.](figure:what_det_tells)

One number tells these three apart, the **determinant**. It says how much a map multiplies areas, and whether it mirrors. The goal of this problem is to see from that number what a map does to a picture and whether it has a way back, and then to write that way back, the **inverse**.

You need the [matrices of turns, stretches and mirrors](concept:plane-transformations), as in *Rotation, Scale, Shear, Mirror*, the [product of two matrices](concept:matrix-multiplication), as in *Order of Composition*, and the [cross product](concept:cross-product) and signed areas of *Normals, Areas and Lines Through Points*. You work with pencil and paper and type your answers into a form; every attempt gets other numbers. The answers are whole numbers, fractions with small denominators, and once a multiple of $\pi$.

Vectors are columns, and a matrix acts on the vector to its right.
