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
An augmentation pipeline stretches a photo, then turns it. A warp turns an image about its centre, not about its corner. A tracker knows the world as camera 1 sees it, and camera 1 as camera 2 sees it. It wants the world as camera 2 sees it. Each of these is several maps, one after the other, and you write each one as a **product** of matrices.

![The letter F with a stretch and a turn, in the two orders. The dashed square is where it started; the blue and orange arrows are where $e_1$ and $e_2$ (the unit arrows along $x$ and $y$) land.](figure:two_orders)

Look at the two results. The two steps are the same; only their order differs, and the pictures do not match. A product of matrices has an order too, and that is where the bugs are. Swap two factors and the code still runs, the shapes still fit, and the wrong numbers look as good as the right ones.

*Points as Rows* defined the product of two matrices and said in one line that you cannot swap its factors. This problem is about that line. You need the matrices of *Rotation, Scale, Shear, Mirror*, the rule $(AB)x = A(Bx)$ of *Points as Rows*, and the pixel $(x, y)$ written as $(x, y, 1)$, from *Normals, Areas and Lines Through Points*. You work by hand: you type matrices and points into a form, and every attempt gets other numbers.

Two conventions hold everywhere. Vectors are columns, and a matrix acts on the vector to its right. And every rotation comes as a matrix, with all its entries: you never have to find an angle or the direction of a turn. Read each page for the order in which its maps act, because that order changes from page to page and from one attempt to the next.

Pencil and paper are enough. Most answers are whole numbers; the others are fractions with 5 below the line.
