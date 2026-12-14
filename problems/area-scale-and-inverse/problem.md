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
To turn or stretch a photo, a library does not push the pixels of the photo to their new places: that would leave holes in the result. It walks over the pixels of the result and asks of each one where it **came from**. *Affine Warp* is built on that question. So the code that warps an image with a map needs a second map, the one that leads back.

Not every map has one. A matrix can press the whole plane flat onto a line, and then nothing can say which of the many points that landed on a pixel was the one it came from. One number tells whether a matrix does that. The same number tells how much the map enlarges or shrinks everything it touches, and whether the picture comes out mirrored. It is the **determinant**.

This problem is about that number and about the way back, the **inverse**. It builds on the matrices of *Rotation, Scale, Shear, Mirror*, on the product of *Order of Composition*, on the cross product and the signed areas of *Normals, Areas and Lines Through Points*, and it picks up a number that *Three Matches, One Affine Map* left unexplained. Everything is done by hand.

There are four checkpoints. Each asks for a few numbers, a vector or a matrix, which you type into a form, and every attempt draws other numbers.

1. **Checkpoint 1**: a warp and a triangle.
2. **Checkpoint 2**: a pipeline of several steps.
3. **Checkpoint 3**: a warp with a shift, and the map that undoes it.
4. **Checkpoint 4**: a matrix with three rows and three columns, one entry of which is still open.

A checkpoint opens once the one before it is accepted. After each, a short page looks back at what your numbers mean, and the last one shows what vision reads off them.

Vectors are columns, and a matrix acts on the vector to its right. Where an answer depends on which way the axes point, or on the order of some points, the page says so. Pencil and paper are enough: the answers are whole numbers, fractions with small denominators, and once a multiple of $\pi$.
