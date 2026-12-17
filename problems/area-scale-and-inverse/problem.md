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
To turn or stretch a photo, a library does not push each pixel of the photo to its new place: that would leave holes in the result. Instead it walks over the pixels of the result and asks each one: where did you **come from**? *Affine Warp* works this way. So to warp an image with a map, you need a second map, the one that leads back.

Not every map has a way back. Look at the three maps below. The first makes the letter larger. The second mirrors it. The third presses the whole plane flat onto a line: many points land on the same place, so no map can send each point back.

![Three maps on the letter F: dashed before, purple after. The blue and orange arrows are the columns of each matrix. The shaded parallelogram is what the map makes of the unit square: blue when the letter stays readable, red when it is mirrored. The third map leaves no parallelogram, only a line.](figure:what_det_tells)

One number tells these three apart. It says how much a map multiplies areas, and whether it mirrors. It is the **determinant**. This problem is about that number and about the way back, the **inverse**.

You need the matrices of *Rotation, Scale, Shear, Mirror*, the product of *Order of Composition*, and the cross product and signed areas of *Normals, Areas and Lines Through Points*. *Three Matches, One Affine Map* left one number unexplained; here you find out what it means. You work by hand: you type numbers, vectors and matrices into a form, and every attempt gets other numbers.

Vectors are columns, and a matrix acts on the vector to its right. When an answer depends on which way the axes point, or on the order of some points, the page says so. Pencil and paper are enough: the answers are whole numbers, fractions with small denominators, and once a multiple of $\pi$.
