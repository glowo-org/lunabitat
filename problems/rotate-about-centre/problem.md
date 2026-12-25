---
title: Order of Composition
subject: linalg
rating: 1200
tags: [linear-algebra, geometry, camera]
similar: [rows-and-transposes, build-a-transform, warp-affine, camera-projection]
skills: [matrix-multiplication, homogeneous-coordinates]
assumes: [homogeneous-coordinates]
gist: "Products as chains of maps, by hand: a stretch and a rotation multiplied in both orders, the 3x3 homogeneous matrix of a turn about an image centre, two rigid motions of space made into one rotation and one translation, and a point followed through the chain."
composer: Fable 5.2
reviewer: Opus 5.5
---
Vision rarely uses one map alone. An augmentation pipeline stretches a photo, then turns it. A tracker goes from the world to camera 1, then from camera 1 to camera 2. One **product** of matrices does the work of such a chain, and this problem is about the order of its factors.

![The letter F with a stretch and a turn, in the two orders. The dashed square is where it started; the blue and orange arrows are where $e_1$ and $e_2$ (the unit arrows along $x$ and $y$) land.](figure:two_orders)

The two steps are the same; only their order differs, and the pictures do not match. That is where the bugs are: swap two factors and the code still runs, the shapes still fit, and the wrong numbers look as good as the right ones.

You need the [matrices of rotations and stretches](concept:plane-transformations), as in *Rotation, Scale, Shear, Mirror*, and the rule $(AB)x = A(Bx)$ of *Points as Rows*. You work with pencil and paper: you type matrices and points into a form, and every attempt gets other numbers. Most answers are whole numbers; the others are fractions with 5 below the line.

Vectors are columns, and a matrix acts on the vector to its right. Every rotation comes as a matrix, with all its entries: you never have to find an angle or the direction of a turn. Read each page for the order in which its maps act: it changes from page to page and from one attempt to the next.
