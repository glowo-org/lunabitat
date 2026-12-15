---
title: Order of Composition
subject: linalg
rating: 1200
tags: [linear-algebra, geometry, camera]
similar: [rows-and-transposes, build-a-transform, warp-affine, camera-projection]
skills: [matrix-product, homogeneous-coordinates]
gist: "Products as chains of maps, by hand: a stretch and a rotation multiplied in both orders, the 3x3 homogeneous matrix of a turn about an image centre, two rigid motions of space made into one rotation and one translation, and a point followed through the chain."
composer: Fable 5.2
reviewer: Opus 5.5
---
An augmentation pipeline stretches a photo, then turns it. A warp turns an image about its centre, not about its corner. A tracker knows the world as one camera sees it, and that camera as the next one sees it, and wants the world as the second camera sees it. Each of these is several maps applied one after the other, and each is written as a **product** of matrices.

A product has an order, and that is where the bugs are. Swap two factors and the code still runs, the shapes still fit, and the numbers that come out look as good as the right ones.

*Points as Rows* defined the product of two matrices and said in one line that its factors cannot be swapped. This problem is about that line. It builds on the matrices of *Rotation, Scale, Shear, Mirror*, on the product and the rule $(AB)x = A(Bx)$ of *Points as Rows*, and on the pixel $(x, y)$ written as $(x, y, 1)$ in *Normals, Areas and Lines Through Points*. Everything is done by hand: you type matrices and points into a form, and every attempt draws other numbers.

Two conventions hold throughout. Vectors are columns, and a matrix acts on the vector to its right. And every rotation is handed to you as a matrix, entries and all: there is no angle to find and no sense of rotation to work out. Read each page for the order in which its maps act, because that changes from one page to the next and from one attempt to the next.

Pencil and paper are enough. Most answers are whole numbers, and the others are fractions with a 5 below the line.
